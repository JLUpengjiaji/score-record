import json
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(SCRIPT_DIR, "grades.json")


def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_data(records):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)
        return True
    except IOError:
        return False


def add_record(records):
    print("\n=== 录入成绩 ===")
    name = input("请输入学生姓名: ").strip()
    if not name:
        print("姓名不能为空！")
        return records

    course = input("请输入课程名称: ").strip()
    if not course:
        print("课程名称不能为空！")
        return records

    try:
        score = float(input("请输入分数: ").strip())
        if score < 0 or score > 100:
            print("分数必须在 0-100 之间！")
            return records
    except ValueError:
        print("请输入有效的数字！")
        return records

    record = {
        "姓名": name,
        "课程": course,
        "分数": score
    }
    records.append(record)

    if save_data(records):
        print("成绩录入成功！")
    else:
        print("保存失败，请检查权限！")

    return records


def list_records(records):
    print("\n=== 成绩列表 ===")
    if not records:
        print("暂无记录。")
        return

    print(f"{'序号':<6}{'姓名':<12}{'课程':<12}{'分数':<8}")
    print("-" * 38)
    for i, record in enumerate(records, 1):
        print(f"{i:<6}{record['姓名']:<12}{record['课程']:<12}{record['分数']:<8}")


def search_records(records):
    print("\n=== 按姓名搜索 ===")
    name = input("请输入要搜索的学生姓名: ").strip()
    if not name:
        print("姓名不能为空！")
        return

    found = [r for r in records if r["姓名"] == name]
    if not found:
        print(f"未找到名为 '{name}' 的记录。")
        return

    print(f"\n找到 {len(found)} 条记录：")
    print(f"{'序号':<6}{'课程':<12}{'分数':<8}")
    print("-" * 28)
    for i, record in enumerate(found, 1):
        print(f"{i:<6}{record['课程']:<12}{record['分数']:<8}")


def delete_record(records):
    print("\n=== 删除记录 ===")
    if not records:
        print("暂无记录可删除。")
        return records

    list_records(records)

    try:
        index = int(input("\n请输入要删除的记录序号 (输入 0 取消): ").strip())
        if index == 0:
            print("已取消删除。")
            return records
        if index < 1 or index > len(records):
            print("无效的序号！")
            return records
    except ValueError:
        print("请输入有效的数字！")
        return records

    deleted = records.pop(index - 1)

    if save_data(records):
        print(f"已删除：{deleted['姓名']} - {deleted['课程']} ({deleted['分数']}分)")
    else:
        print("保存失败，请检查权限！")
        records.append(deleted)

    return records


def calculate_average(records):
    print("\n=== 学生平均分 ===")
    if not records:
        print("暂无记录。")
        return

    student_scores = {}
    for record in records:
        name = record["姓名"]
        if name not in student_scores:
            student_scores[name] = []
        student_scores[name].append(record["分数"])

    print(f"{'姓名':<12}{'课程数':<8}{'平均分':<10}")
    print("-" * 30)
    for name, scores in student_scores.items():
        avg = sum(scores) / len(scores)
        print(f"{name:<12}{len(scores):<8}{avg:<10.2f}")


def show_menu():
    print("\n" + "=" * 30)
    print("      成绩记录本")
    print("=" * 30)
    print("1. 录入成绩")
    print("2. 查看成绩列表")
    print("3. 按姓名搜索")
    print("4. 删除记录")
    print("5. 查看学生平均分")
    print("6. 退出程序")
    print("=" * 30)


def main():
    records = load_data()

    while True:
        show_menu()
        choice = input("\n请选择操作 (1-6): ").strip()

        if choice == "1":
            records = add_record(records)
        elif choice == "2":
            list_records(records)
        elif choice == "3":
            search_records(records)
        elif choice == "4":
            records = delete_record(records)
        elif choice == "5":
            calculate_average(records)
        elif choice == "6":
            print("\n感谢使用，再见！")
            break
        else:
            print("\n无效的选择，请输入 1-6 之间的数字。")

        input("\n按回车键返回菜单...")


if __name__ == "__main__":
    main()
