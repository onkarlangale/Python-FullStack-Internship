import json
from pathlib import Path


class RecordDataProcessor:
    def __init__(self, data_file: str = "records_data.json"):
        self.data_file = Path(data_file)
        self.records: list[dict] = []
        self.categories: set[str] = set()
        self.load_from_file()

    def _sync_categories(self):
        self.categories = {r["category"] for r in self.records if "category" in r}

    def add_record(self, record_id: int, name: str, category: str, score_or_salary: float, record_type: str = "Student"):
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        if any(r["id"] == record_id for r in self.records):
            raise ValueError(f"Record with ID {record_id} already exists.")

        entry = {
            "id": int(record_id),
            "name": name.strip().title(),
            "type": record_type.strip().title(),
            "category": category.strip().title(),
            "metric": round(float(score_or_salary), 2),
        }
        self.records.append(entry)
        self._sync_categories()

    def search_by_id(self, record_id: int) -> list[dict]:
        return [r for r in self.records if r["id"] == record_id]

    def search_by_name(self, query_name: str) -> list[dict]:
        q = query_name.strip().lower()
        return [r for r in self.records if q in r["name"].lower()]

    def sort_records(self, by: str = "name", descending: bool = False) -> list[dict]:
        key_map = {
            "name": lambda r: r["name"].lower(),
            "marks": lambda r: r["metric"],
            "salary": lambda r: r["metric"],
            "id": lambda r: r["id"],
        }
        if by not in key_map:
            raise ValueError("Sort key must be 'name', 'marks', 'salary', or 'id'.")
        return sorted(self.records, key=key_map[by], reverse=descending)

    def get_summary_tuples(self) -> list[tuple]:
        # Returns immutable summary tuples: (id, name, category, metric)
        return [(r["id"], r["name"], r["category"], r["metric"]) for r in self.records]

    def save_to_file(self):
        try:
            with self.data_file.open("w", encoding="utf-8") as f:
                json.dump(self.records, f, indent=2)
        except OSError as exc:
            raise RuntimeError(f"Failed to write file '{self.data_file}': {exc}") from exc

    def load_from_file(self):
        if not self.data_file.exists():
            self.records = []
            return
        try:
            with self.data_file.open("r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list):
                self.records = data
                self._sync_categories()
            else:
                self.records = []
        except (OSError, json.JSONDecodeError) as exc:
            print(f"Warning: Could not load '{self.data_file}' ({exc}). Starting with empty list.")
            self.records = []

    def display_records(self, items: list[dict] | None = None):
        rows = items if items is not None else self.records
        if not rows:
            print("No matching records found.")
            return
        print("\nID    | Name                 | Type     | Category             | Marks/Salary")
        print("-" * 78)
        for r in rows:
            print(f"{r['id']:<5} | {r['name']:<20} | {r['type']:<8} | {r['category']:<20} | {r['metric']:>12.2f}")


def main():
    processor = RecordDataProcessor("records_data.json")
    if not processor.records:
        processor.add_record(1, "Onkar Langale", "Python Full Stack", 89.50, "Student")
        processor.add_record(2, "Rohan Deshmukh", "Computer Science", 84.00, "Student")
        processor.add_record(3, "Omkar Joshi", "Engineering", 45000.00, "Employee")
        processor.save_to_file()

    while True:
        print("\n=== Student / Employee Data Processing Application ===")
        print("1. Add Record (Student / Employee)")
        print("2. View All Records")
        print("3. Search by ID")
        print("4. Search by Name")
        print("5. Sort by Name")
        print("6. Sort by Marks / Salary")
        print("7. Save & Exit")

        choice = input("Enter choice (1-7): ").strip()
        try:
            if choice == "1":
                rid = int(input("Enter ID: "))
                name = input("Enter Name: ").strip()
                rtype = input("Enter Type (Student / Employee): ").strip() or "Student"
                cat = input("Enter Course / Department: ").strip()
                metric = float(input("Enter Marks (%) or Salary: "))
                processor.add_record(rid, name, cat, metric, rtype)
                processor.save_to_file()
                print("Record saved.")
            elif choice == "2":
                processor.display_records()
            elif choice == "3":
                rid = int(input("Enter ID to search: "))
                processor.display_records(processor.search_by_id(rid))
            elif choice == "4":
                qname = input("Enter Name to search: ").strip()
                processor.display_records(processor.search_by_name(qname))
            elif choice == "5":
                desc = input("Descending order? (y/n): ").strip().lower() == "y"
                processor.display_records(processor.sort_records(by="name", descending=desc))
            elif choice == "6":
                desc = input("Highest first? (y/n): ").strip().lower() == "y"
                processor.display_records(processor.sort_records(by="marks", descending=desc))
            elif choice == "7":
                processor.save_to_file()
                print("All records saved to file. Goodbye!")
                break
            else:
                print("Invalid option. Choose 1-7.")
        except ValueError as exc:
            print(f"Input Error: {exc}")
        except RuntimeError as exc:
            print(f"File Error: {exc}")


if __name__ == "__main__":
    main()
