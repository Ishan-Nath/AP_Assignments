class ScoreProcessor:

    def process_score_file(self, file_path: str) -> int:

        try:
            # Open and read file
            with open(file_path, "r") as file:
                data = file.read().strip()

                # Convert to integer
                score = int(data)

                # Multiply by 10
                result = score * 10

        except FileNotFoundError:
            print("Error: File not found")
            raise

        except ValueError:
            print("Error: Invalid number format in file")
            raise

        else:
            print("Data processed successfully")
            return result

        finally:
            print("File cleanup completed")


# Optional direct execution
if __name__ == "__main__":

    processor = ScoreProcessor()

    try:
        output = processor.process_score_file("score.txt")
        print("Final Result:", output)

    except Exception as e:
        print("Program ended with error:", e)