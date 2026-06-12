import { useState, useMemo } from "react";

// ─── Initial seed data ───────────────────────────────────────────────────────
const SEED_STUDENTS = [
  { id: 1, name: "Aarav Mehta",   enrolledCourses: new Set(["DSA", "OS", "DBMS"]),     gpa: 3.8 },
  { id: 2, name: "Priya Sharma",  enrolledCourses: new Set(["ML", "DSA", "Networks"]),  gpa: 3.5 },
  { id: 3, name: "Rohan Das",     enrolledCourses: new Set(["OS", "Networks", "DBMS"]), gpa: 3.2 },
  { id: 4, name: "Sneha Iyer",    enrolledCourses: new Set(["ML", "DSA"]),              gpa: 3.9 },
  { id: 5, name: "Kabir Bose",    enrolledCourses: new Set(["DBMS", "Networks"]),       gpa: 3.1 },
];

// Build initial Map<id, student>
const buildMap = (arr) => new Map(arr.map((s) => [s.id, s]));

// ─── Colour helpers ───────────────────────────────────────────────────────────
const COURSE_COLORS = {
  DSA:      { bg: "#EEF2FF", text: "#3730A3" },
  OS:       { bg: "#FEF3C7", text: "#92400E" },
  DBMS:     { bg: "#DCFCE7", text: "#166534" },
  ML:       { bg: "#FAE8FF", text: "#7C3AED" },
  Networks: { bg: "#FFE4E6", text: "#9F1239" },
};
const courseStyle = (c) =>
  COURSE_COLORS[c] ?? { bg: "#F1F5F9", text: "#334155" };

const gpaColor = (g) =>
  g >= 3.7 ? "#16A34A" : g >= 3.4 ? "#CA8A04" : "#DC2626";

const avatarColor = (name) => {
  const hues = [210, 260, 140, 0, 180, 320, 45];
  return `hsl(${hues[name.charCodeAt(0) % hues.length]}, 55%, 62%)`;
};

const initials = (name) =>
  name.split(" ").map((w) => w[0]).join("").slice(0, 2).toUpperCase();

export default function CourseEnrollmentDashboard() {
  // ── State ──────────────────────────────────────────────────────────────────
  // studentMap: Map<id, student>  (source of truth)
  const [studentMap, setStudentMap] = useState(() => buildMap(SEED_STUDENTS));
  const [filterCourse, setFilterCourse] = useState("");

  // Add-student form
  const [form, setForm] = useState({ name: "", courses: "", gpa: "" });
  const [formError, setFormError] = useState("");

  // ── Derived data (useMemo for performance) ─────────────────────────────────
  // Convert Map values → array
  const allStudents = useMemo(() => [...studentMap.values()], [studentMap]);

  // d) All unique courses via Set + reduce
  // Time complexity: O(n * k) where k = avg courses per student
  const allCourses = useMemo(
    () =>
      [...allStudents
        .reduce((acc, s) => {
          s.enrolledCourses.forEach((c) => acc.add(c));
          return acc;
        }, new Set())
      ].sort(),
    [allStudents]
  );

  // c) Sort by GPA descending
  const sortedStudents = useMemo(
    () => [...allStudents].sort((a, b) => b.gpa - a.gpa),
    [allStudents]
  );

  // e) Filter by course
  // Time complexity: O(n) — one pass; Set.has() is O(1) → overall O(n)
  const displayedStudents = useMemo(
    () =>
      filterCourse
        ? sortedStudents.filter((s) => s.enrolledCourses.has(filterCourse))
        : sortedStudents,
    [sortedStudents, filterCourse]
  );

  // Stats via reduce
  const avgGpa = useMemo(
    () =>
      allStudents.length
        ? (allStudents.reduce((s, st) => s + st.gpa, 0) / allStudents.length).toFixed(2)
        : "—",
    [allStudents]
  );

  // ── Handlers ───────────────────────────────────────────────────────────────
  // b) Remove student — immutable update
  const removeStudent = (id) => {
    setStudentMap((prev) => {
      const next = new Map(prev);   // spread equivalent for Map
      next.delete(id);
      return next;
    });
  };

  // a) Add student
  const handleAdd = () => {
    setFormError("");
    const name = form.name.trim();
    const gpa  = parseFloat(form.gpa);
    const courses = form.courses
      .split(",")
      .map((c) => c.trim())
      .filter(Boolean);

    if (!name)                       return setFormError("Name is required.");
    if (isNaN(gpa) || gpa < 0 || gpa > 4) return setFormError("GPA must be 0 – 4.");
    if (!courses.length)             return setFormError("Enter at least one course.");

    const newId = Math.max(0, ...allStudents.map((s) => s.id)) + 1;
    const newStudent = {
      id: newId,
      name,
      enrolledCourses: new Set(courses),
      gpa,
    };

    // Immutable Map update via spread-equivalent (new Map + set)
    setStudentMap((prev) => new Map([...prev, [newId, newStudent]]));
    setForm({ name: "", courses: "", gpa: "" });
  };

  // ── Render ─────────────────────────────────────────────────────────────────
  return (
    <div style={{ fontFamily: "system-ui, sans-serif", maxWidth: 860, margin: "0 auto", padding: "1.5rem 1rem", color: "#111" }}>

      {/* Header */}
      <div style={{ marginBottom: "1.5rem" }}>
        <h1 style={{ fontSize: 22, fontWeight: 600, margin: 0 }}>Course Enrollment Dashboard</h1>
        <p style={{ fontSize: 13, color: "#64748B", margin: "4px 0 0" }}>
          Manage students · sorted by GPA (descending) · O(n) course filter
        </p>
      </div>

      {/* Stats row */}
      <div style={{ display: "grid", gridTemplateColumns: "repeat(3,1fr)", gap: 12, marginBottom: "1.5rem" }}>
        {[
          { label: "Total students",  value: allStudents.length },
          { label: "Unique courses",  value: allCourses.length  },
          { label: "Average GPA",     value: avgGpa             },
        ].map(({ label, value }) => (
          <div key={label} style={{ background: "#F8FAFC", border: "0.5px solid #E2E8F0", borderRadius: 10, padding: "0.9rem 1rem" }}>
            <p style={{ fontSize: 12, color: "#64748B", margin: "0 0 4px", textTransform: "uppercase", letterSpacing: "0.05em" }}>{label}</p>
            <p style={{ fontSize: 24, fontWeight: 600, margin: 0 }}>{value}</p>
          </div>
        ))}
      </div>

      {/* Courses legend */}
      <div style={{ display: "flex", flexWrap: "wrap", gap: 6, marginBottom: "1.25rem" }}>
        <span style={{ fontSize: 12, color: "#64748B", alignSelf: "center", marginRight: 4 }}>All courses:</span>
        {allCourses.map((c) => {
          const cs = courseStyle(c);
          return (
            <span key={c} style={{ background: cs.bg, color: cs.text, borderRadius: 999, padding: "3px 10px", fontSize: 12, fontWeight: 500 }}>
              {c}
            </span>
          );
        })}
      </div>

      {/* Filter + Add row */}
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 12, marginBottom: "1.5rem" }}>
        {/* Filter */}
        <div style={{ background: "#fff", border: "0.5px solid #E2E8F0", borderRadius: 10, padding: "1rem" }}>
          <p style={{ fontSize: 13, fontWeight: 500, margin: "0 0 8px" }}>Filter by course</p>
          <select
            value={filterCourse}
            onChange={(e) => setFilterCourse(e.target.value)}
            style={{ width: "100%", padding: "7px 10px", borderRadius: 6, border: "0.5px solid #CBD5E1", fontSize: 13, background: "#F8FAFC", color: "#111", cursor: "pointer" }}
          >
            <option value="">— Show all students —</option>
            {allCourses.map((c) => <option key={c} value={c}>{c}</option>)}
          </select>
          {filterCourse && (
            <p style={{ fontSize: 12, color: "#64748B", margin: "8px 0 0" }}>
              Showing {displayedStudents.length} of {allStudents.length} student{allStudents.length !== 1 ? "s" : ""}
              &nbsp;·&nbsp;<span style={{ color: "#2563EB", cursor: "pointer", textDecoration: "underline" }} onClick={() => setFilterCourse("")}>Clear</span>
            </p>
          )}
        </div>

        {/* Add student form */}
        <div style={{ background: "#fff", border: "0.5px solid #E2E8F0", borderRadius: 10, padding: "1rem" }}>
          <p style={{ fontSize: 13, fontWeight: 500, margin: "0 0 8px" }}>Add new student</p>
          <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
            {[
              { key: "name",    placeholder: "Full name",             type: "text"   },
              { key: "courses", placeholder: "Courses (comma-separated)", type: "text" },
              { key: "gpa",     placeholder: "GPA (0 – 4)",           type: "number" },
            ].map(({ key, placeholder, type }) => (
              <input
                key={key}
                type={type}
                placeholder={placeholder}
                value={form[key]}
                min={type === "number" ? 0 : undefined}
                max={type === "number" ? 4 : undefined}
                step={type === "number" ? 0.01 : undefined}
                onChange={(e) => setForm((p) => ({ ...p, [key]: e.target.value }))}
                style={{ padding: "6px 10px", borderRadius: 6, border: "0.5px solid #CBD5E1", fontSize: 13, background: "#F8FAFC", color: "#111" }}
              />
            ))}
            {formError && <p style={{ color: "#DC2626", fontSize: 12, margin: 0 }}>{formError}</p>}
            <button
              onClick={handleAdd}
              style={{ marginTop: 2, padding: "7px", borderRadius: 6, border: "none", background: "#1D4ED8", color: "#fff", fontSize: 13, fontWeight: 500, cursor: "pointer" }}
            >
              Add student
            </button>
          </div>
        </div>
      </div>

      {/* Student cards */}
      {displayedStudents.length === 0 ? (
        <div style={{ textAlign: "center", padding: "3rem", color: "#94A3B8", fontSize: 14 }}>
          No students match this filter.
        </div>
      ) : (
        <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
          {/* Use .map() on array converted from Set (via filter above) */}
          {displayedStudents.map((s, rank) => (
            <div
              key={s.id}
              style={{ background: "#fff", border: "0.5px solid #E2E8F0", borderRadius: 10, padding: "0.9rem 1.1rem", display: "flex", alignItems: "center", gap: 14 }}
            >
              {/* Rank */}
              <span style={{ fontSize: 12, color: "#CBD5E1", fontWeight: 600, minWidth: 20, textAlign: "right" }}>#{rank + 1}</span>

              {/* Avatar */}
              <div style={{ width: 38, height: 38, borderRadius: "50%", background: avatarColor(s.name), display: "flex", alignItems: "center", justifyContent: "center", fontSize: 13, fontWeight: 600, color: "#fff", flexShrink: 0 }}>
                {initials(s.name)}
              </div>

              {/* Name + courses */}
              <div style={{ flex: 1, minWidth: 0 }}>
                <p style={{ margin: 0, fontWeight: 500, fontSize: 14 }}>{s.name}</p>
                <div style={{ display: "flex", flexWrap: "wrap", gap: 4, marginTop: 5 }}>
                  {/* Convert Set → array before rendering */}
                  {[...s.enrolledCourses].sort().map((c) => {
                    const cs = courseStyle(c);
                    return (
                      <span key={c} style={{ background: cs.bg, color: cs.text, borderRadius: 999, padding: "2px 8px", fontSize: 11, fontWeight: 500 }}>
                        {c}
                      </span>
                    );
                  })}
                </div>
              </div>

              {/* GPA */}
              <div style={{ textAlign: "center", marginRight: 8 }}>
                <p style={{ margin: 0, fontSize: 18, fontWeight: 700, color: gpaColor(s.gpa) }}>{s.gpa.toFixed(2)}</p>
                <p style={{ margin: 0, fontSize: 10, color: "#94A3B8", letterSpacing: "0.05em" }}>GPA</p>
              </div>

              {/* Courses count badge */}
              <div style={{ background: "#F1F5F9", borderRadius: 6, padding: "4px 8px", textAlign: "center", minWidth: 40 }}>
                <p style={{ margin: 0, fontSize: 14, fontWeight: 600 }}>{s.enrolledCourses.size}</p>
                <p style={{ margin: 0, fontSize: 10, color: "#94A3B8" }}>courses</p>
              </div>

              {/* Remove */}
              <button
                onClick={() => removeStudent(s.id)}
                aria-label={`Remove ${s.name}`}
                style={{ background: "none", border: "0.5px solid #FCA5A5", borderRadius: 6, color: "#DC2626", padding: "5px 8px", cursor: "pointer", fontSize: 12, flexShrink: 0 }}
              >
                Remove
              </button>
            </div>
          ))}
        </div>
      )}

      {/* Complexity note */}
      <div style={{ marginTop: "2rem", background: "#F0FDF4", border: "0.5px solid #86EFAC", borderRadius: 10, padding: "0.9rem 1rem" }}>
        <p style={{ fontWeight: 500, fontSize: 13, margin: "0 0 6px", color: "#15803D" }}>⏱ Time complexity — filtering students by course</p>
        <p style={{ fontSize: 12, color: "#166534", margin: 0, lineHeight: 1.7 }}>
          <strong>O(n)</strong> — where <em>n</em> = number of students.<br />
          The <code style={{ background: "#DCFCE7", borderRadius: 3, padding: "1px 4px" }}>filter()</code> iterates once over all students (O(n)) and for each student calls{" "}
          <code style={{ background: "#DCFCE7", borderRadius: 3, padding: "1px 4px" }}>Set.has(course)</code> which is <strong>O(1)</strong> on average (hash lookup).<br />
          Total: <strong>O(n × 1) = O(n)</strong>. If a plain array were used for courses, membership checks would be O(k) per student, making the overall filter O(n × k).
        </p>
      </div>
    </div>
  );
}