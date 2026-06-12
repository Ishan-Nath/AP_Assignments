"""
E-Commerce Order Processing System
===================================
Designed with SOLID Principles:
  SRP  - Each class has one job
  OCP  - Open for extension, closed for modification
  LSP  - Subtypes are substitutable for their base types
  ISP  - Small, role-specific interfaces (ABCs)
  DIP  - High-level modules depend on abstractions, not concretions
"""

from __future__ import annotations
import uuid
import json
import datetime
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import List


# ─────────────────────────────────────────────
# DOMAIN MODELS
# ─────────────────────────────────────────────

class OrderStatus(Enum):
    PENDING   = "PENDING"
    CONFIRMED = "CONFIRMED"
    FAILED    = "FAILED"


@dataclass
class OrderItem:
    product_id: str
    name: str
    quantity: int
    unit_price: float

    @property
    def total(self) -> float:
        return self.quantity * self.unit_price


@dataclass
class Order:
    """
    Pure data model — no business logic, no I/O.
    SRP: holds only order state.
    """
    customer_id: str
    customer_email: str
    customer_phone: str
    items: List[OrderItem]
    order_id: str            = field(default_factory=lambda: str(uuid.uuid4()))
    status: OrderStatus      = OrderStatus.PENDING
    created_at: str          = field(default_factory=lambda: datetime.datetime.now().isoformat())
    discount_amount: float   = 0.0
    metadata: dict           = field(default_factory=dict)

    @property
    def subtotal(self) -> float:
        return sum(item.total for item in self.items)

    @property
    def total_amount(self) -> float:
        return max(0.0, self.subtotal - self.discount_amount)

    def to_dict(self) -> dict:
        return {
            "order_id":       self.order_id,
            "customer_id":    self.customer_id,
            "customer_email": self.customer_email,
            "customer_phone": self.customer_phone,
            "items": [
                {
                    "product_id": i.product_id,
                    "name":       i.name,
                    "quantity":   i.quantity,
                    "unit_price": i.unit_price,
                    "total":      i.total,
                }
                for i in self.items
            ],
            "subtotal":        self.subtotal,
            "discount_amount": self.discount_amount,
            "total_amount":    self.total_amount,
            "status":          self.status.value,
            "created_at":      self.created_at,
            "metadata":        self.metadata,
        }


# ─────────────────────────────────────────────
# PAYMENT ABSTRACTIONS & IMPLEMENTATIONS
# ISP: IPaymentProcessor is lean — only process() + label
# OCP: Add new methods without touching existing code
# LSP: Every processor works identically through the interface
# ─────────────────────────────────────────────

class IPaymentProcessor(ABC):
    """
    ISP: Single-purpose interface for payment processing.
    """
    @abstractmethod
    def process(self, order: Order) -> bool:
        """Returns True on success, False on failure."""

    @property
    @abstractmethod
    def label(self) -> str:
        """Human-readable name for this payment method."""


class CreditCardProcessor(IPaymentProcessor):
    """
    Concrete payment processor — Credit Card.
    LSP: substitutable wherever IPaymentProcessor is expected.
    """
    def __init__(self, card_number: str, expiry: str, cvv: str):
        self._card_number = card_number
        self._expiry      = expiry
        self._cvv         = cvv

    @property
    def label(self) -> str:
        return "Credit Card"

    def process(self, order: Order) -> bool:
        # Simulate gateway call
        masked = f"****-****-****-{self._card_number[-4:]}"
        print(f"  [CreditCard] Charging ₹{order.total_amount:.2f} to {masked}")
        # Inject payment metadata into the order for traceability
        order.metadata["payment_method"]     = self.label
        order.metadata["payment_card_last4"] = self._card_number[-4:]
        return True   # In production: call real gateway, handle exceptions


class UPIProcessor(IPaymentProcessor):
    def __init__(self, upi_id: str):
        self._upi_id = upi_id

    @property
    def label(self) -> str:
        return "UPI"

    def process(self, order: Order) -> bool:
        print(f"  [UPI] Initiating ₹{order.total_amount:.2f} payment via {self._upi_id}")
        order.metadata["payment_method"] = self.label
        order.metadata["upi_id"]         = self._upi_id
        return True


class WalletProcessor(IPaymentProcessor):
    def __init__(self, wallet_id: str, balance: float):
        self._wallet_id = wallet_id
        self._balance   = balance

    @property
    def label(self) -> str:
        return "Wallet"

    def process(self, order: Order) -> bool:
        if self._balance < order.total_amount:
            print(f"  [Wallet] Insufficient balance (₹{self._balance:.2f} < ₹{order.total_amount:.2f})")
            return False
        self._balance -= order.total_amount
        print(f"  [Wallet] Debited ₹{order.total_amount:.2f} from wallet {self._wallet_id}. Remaining: ₹{self._balance:.2f}")
        order.metadata["payment_method"] = self.label
        order.metadata["wallet_id"]      = self._wallet_id
        return True


# ─────────────────────────────────────────────
# NOTIFICATION ABSTRACTIONS & IMPLEMENTATIONS
# ISP: INotifier has a single method — notify()
# OCP: Add Push, WhatsApp, Slack without any modification
# ─────────────────────────────────────────────

class INotifier(ABC):
    """
    ISP: Focused solely on sending a notification for an order.
    """
    @abstractmethod
    def notify(self, order: Order) -> None:
        pass

    @property
    @abstractmethod
    def channel(self) -> str:
        pass


class EmailNotifier(INotifier):
    def __init__(self, smtp_host: str = "smtp.example.com"):
        self._smtp_host = smtp_host

    @property
    def channel(self) -> str:
        return "Email"

    def notify(self, order: Order) -> None:
        print(f"  [Email → {order.customer_email}] "
              f"Order #{order.order_id[:8]} confirmed! Total: ₹{order.total_amount:.2f}")


class SMSNotifier(INotifier):
    def __init__(self, sms_gateway: str = "gateway.example.com"):
        self._gateway = sms_gateway

    @property
    def channel(self) -> str:
        return "SMS"

    def notify(self, order: Order) -> None:
        print(f"  [SMS → {order.customer_phone}] "
              f"Your order #{order.order_id[:8]} is confirmed. Amount: ₹{order.total_amount:.2f}")


class PushNotifier(INotifier):
    def __init__(self, device_token: str):
        self._device_token = device_token

    @property
    def channel(self) -> str:
        return "Push"

    def notify(self, order: Order) -> None:
        print(f"  [Push → device:{self._device_token[:8]}...] "
              f"🛍️ Order #{order.order_id[:8]} placed successfully!")


# ─────────────────────────────────────────────
# STORAGE ABSTRACTIONS & IMPLEMENTATIONS
# ISP: IOrderStorage has save() + find_by_id() only
# OCP: Add Redis, MongoDB, S3 without changing OrderService
# ─────────────────────────────────────────────

class IOrderStorage(ABC):
    """
    ISP: Only the operations an order storage must support.
    """
    @abstractmethod
    def save(self, order: Order) -> None:
        pass

    @abstractmethod
    def find_by_id(self, order_id: str) -> dict | None:
        pass


class InMemoryStorage(IOrderStorage):
    """
    In-memory store — useful for testing.
    """
    def __init__(self):
        self._store: dict[str, dict] = {}

    def save(self, order: Order) -> None:
        self._store[order.order_id] = order.to_dict()
        print(f"  [InMemory] Order {order.order_id[:8]} saved in memory.")

    def find_by_id(self, order_id: str) -> dict | None:
        return self._store.get(order_id)


class FileStorage(IOrderStorage):
    """
    Persists orders as JSON lines in a flat file.
    """
    def __init__(self, filepath: str = "orders.jsonl"):
        self._filepath = filepath

    def save(self, order: Order) -> None:
        with open(self._filepath, "a", encoding="utf-8") as f:
            f.write(json.dumps(order.to_dict()) + "\n")
        print(f"  [File] Order {order.order_id[:8]} appended to {self._filepath}")

    def find_by_id(self, order_id: str) -> dict | None:
        try:
            with open(self._filepath, "r", encoding="utf-8") as f:
                for line in f:
                    record = json.loads(line.strip())
                    if record.get("order_id") == order_id:
                        return record
        except FileNotFoundError:
            pass
        return None


class DatabaseStorage(IOrderStorage):
    """
    Simulates a relational DB (replace with SQLAlchemy / psycopg2 in production).
    """
    def __init__(self, connection_string: str = "postgresql://localhost/ecommerce"):
        self._conn_str = connection_string
        self._db: dict[str, dict] = {}  # simulated table

    def save(self, order: Order) -> None:
        self._db[order.order_id] = order.to_dict()
        print(f"  [DB → {self._conn_str}] INSERT order {order.order_id[:8]}")

    def find_by_id(self, order_id: str) -> dict | None:
        return self._db.get(order_id)


# ─────────────────────────────────────────────
# ORDER TYPE ABSTRACTIONS & IMPLEMENTATIONS
# OCP + LSP: New order types (subscription, flash-sale) can be
#            added; all subtypes are substitutable.
# ─────────────────────────────────────────────

class IOrderProcessor(ABC):
    """
    ISP: Dedicated interface for order-type specific business logic.
    """
    @abstractmethod
    def prepare(self, order: Order) -> Order:
        """Apply order-type-specific transformations before payment."""


class RegularOrderProcessor(IOrderProcessor):
    def prepare(self, order: Order) -> Order:
        print(f"  [Order Type: Regular] No special processing.")
        order.metadata["order_type"] = "REGULAR"
        return order


class DiscountedOrderProcessor(IOrderProcessor):
    def __init__(self, discount_percent: float):
        self._discount_percent = discount_percent

    def prepare(self, order: Order) -> Order:
        discount = order.subtotal * (self._discount_percent / 100)
        order.discount_amount = discount
        print(f"  [Order Type: Discounted] Applied {self._discount_percent}% → -₹{discount:.2f}")
        order.metadata["order_type"]       = "DISCOUNTED"
        order.metadata["discount_percent"] = self._discount_percent
        return order


class PriorityOrderProcessor(IOrderProcessor):
    PRIORITY_FEE = 49.0   # flat express handling fee

    def prepare(self, order: Order) -> Order:
        # Add a priority surcharge as a fake item
        priority_item = OrderItem(
            product_id="PRIORITY_FEE",
            name="Priority Handling Fee",
            quantity=1,
            unit_price=self.PRIORITY_FEE,
        )
        order.items.append(priority_item)
        print(f"  [Order Type: Priority] Added ₹{self.PRIORITY_FEE} priority fee. "
              f"New total: ₹{order.total_amount:.2f}")
        order.metadata["order_type"] = "PRIORITY"
        return order


# ─────────────────────────────────────────────
# ORDER SERVICE  — High-Level Module
# DIP: Depends ONLY on abstractions (interfaces), never concretions.
# SRP: Orchestrates the order lifecycle; delegates all specifics.
# ─────────────────────────────────────────────

class OrderService:
    """
    High-level orchestrator.

    DIP: all dependencies are injected as abstractions.
    SRP: responsible only for the order workflow.
    """

    def __init__(
        self,
        payment_processor: IPaymentProcessor,
        notifiers:         List[INotifier],
        storage:           IOrderStorage,
        order_processor:   IOrderProcessor,
    ):
        self._payment   = payment_processor
        self._notifiers = notifiers
        self._storage   = storage
        self._order_proc = order_processor

    def place_order(self, order: Order) -> Order:
        print(f"\n{'='*60}")
        print(f" PLACING ORDER  #{order.order_id[:8]}")
        print(f"{'='*60}")

        # Step 1 — Apply order-type-specific logic (discount, priority, etc.)
        print("\n[1] Preparing order ...")
        order = self._order_proc.prepare(order)

        # Step 2 — Process payment
        print(f"\n[2] Processing payment via {self._payment.label} ...")
        success = self._payment.process(order)

        if not success:
            order.status = OrderStatus.FAILED
            print(f"\n❌ Payment FAILED. Order #{order.order_id[:8]} could not be completed.")
            self._storage.save(order)
            return order

        order.status = OrderStatus.CONFIRMED
        print(f"  ✅ Payment successful!")

        # Step 3 — Send notifications
        print(f"\n[3] Sending notifications ...")
        for notifier in self._notifiers:
            notifier.notify(order)

        # Step 4 — Persist order
        print(f"\n[4] Saving order data ...")
        self._storage.save(order)

        print(f"\n✅ Order #{order.order_id[:8]} CONFIRMED  |  Total: ₹{order.total_amount:.2f}")
        print(f"{'='*60}\n")
        return order


# ─────────────────────────────────────────────
# DEMO / MAIN
# ─────────────────────────────────────────────

def make_sample_order(**kwargs) -> Order:
    items = [
        OrderItem("P001", "Wireless Headphones",  1, 2499.0),
        OrderItem("P002", "USB-C Cable (2-pack)", 2,  299.0),
    ]
    return Order(
        customer_id="CUST-42",
        customer_email="rahul@example.com",
        customer_phone="+91-98765-43210",
        items=items,
        **kwargs,
    )


if __name__ == "__main__":

    # ── Scenario 1: Regular order, Credit Card, Email + SMS, In-Memory ──
    print("\n" + "━"*60)
    print("  SCENARIO 1 — Regular Order | Credit Card | Email+SMS")
    print("━"*60)

    service1 = OrderService(
        payment_processor = CreditCardProcessor("4111111111111234", "12/27", "123"),
        notifiers         = [EmailNotifier(), SMSNotifier()],
        storage           = InMemoryStorage(),
        order_processor   = RegularOrderProcessor(),
    )
    order1 = service1.place_order(make_sample_order())


    # ── Scenario 2: Discounted order, UPI, Push notification, File storage ──
    print("\n" + "━"*60)
    print("  SCENARIO 2 — Discounted Order (15%) | UPI | Push | File")
    print("━"*60)

    service2 = OrderService(
        payment_processor = UPIProcessor("rahul@okaxis"),
        notifiers         = [PushNotifier("device-token-xyz-987654")],
        storage           = FileStorage("orders.jsonl"),
        order_processor   = DiscountedOrderProcessor(discount_percent=15),
    )
    order2 = service2.place_order(make_sample_order())


    # ── Scenario 3: Priority order, Wallet with sufficient balance ──
    print("\n" + "━"*60)
    print("  SCENARIO 3 — Priority Order | Wallet | Email+Push | DB")
    print("━"*60)

    service3 = OrderService(
        payment_processor = WalletProcessor("WALLET-007", balance=5000.0),
        notifiers         = [EmailNotifier(), PushNotifier("device-abc-111222")],
        storage           = DatabaseStorage("postgresql://prod-db/ecommerce"),
        order_processor   = PriorityOrderProcessor(),
    )
    order3 = service3.place_order(make_sample_order())


    # ── Scenario 4: Wallet with INSUFFICIENT balance (failure path) ──
    print("\n" + "━"*60)
    print("  SCENARIO 4 — Insufficient Wallet Balance (failure path)")
    print("━"*60)

    service4 = OrderService(
        payment_processor = WalletProcessor("WALLET-EMPTY", balance=100.0),
        notifiers         = [EmailNotifier()],
        storage           = InMemoryStorage(),
        order_processor   = RegularOrderProcessor(),
    )
    order4 = service4.place_order(make_sample_order())

    print("\nFinal order statuses:")
    for label, o in [("S1", order1), ("S2", order2), ("S3", order3), ("S4", order4)]:
        print(f"  {label}: #{o.order_id[:8]} → {o.status.value}  ₹{o.total_amount:.2f}")