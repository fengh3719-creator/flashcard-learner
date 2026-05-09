#!/usr/bin/env python3
"""
背单词小工具 - Flashcard Learner
功能：随机抽取单词卡、认识/不认识标记、学习记录统计、间隔重复复习
"""

import json
import random
from pathlib import Path
from datetime import datetime, timedelta

DATA_DIR = Path(__file__).parent / "data"
RECORD_FILE = DATA_DIR / "records.json"
WORDS_FILE = DATA_DIR / "words.json"


def init_data():
    """初始化数据目录和默认单词库"""
    DATA_DIR.mkdir(exist_ok=True)

    if not WORDS_FILE.exists():
        default_words = [
            # 编程基础
            {"word": "algorithm", "meaning": "算法", "example": "The algorithm is efficient."},
            {"word": "variable", "meaning": "变量", "example": "x is a variable."},
            {"word": "function", "meaning": "函数", "example": "Define a function."},
            {"word": "loop", "meaning": "循环", "example": "For loop, while loop."},
            {"word": "array", "meaning": "数组", "example": "Create an array."},
            {"word": "dictionary", "meaning": "字典", "example": "Dict in Python."},
            {"word": "class", "meaning": "类", "example": "Define a class."},
            {"word": "object", "meaning": "对象", "example": "Create an object."},
            {"word": "inheritance", "meaning": "继承", "example": "Class inheritance."},
            {"word": "recursion", "meaning": "递归", "example": "Use recursion."},
            {"word": "debug", "meaning": "调试", "example": "Debug the code."},
            {"word": "compile", "meaning": "编译", "example": "Compile the program."},
            {"word": "runtime", "meaning": "运行时", "example": "Runtime error."},
            {"word": "syntax", "meaning": "语法", "example": "Syntax error."},
            {"word": "constant", "meaning": "常量", "example": "Define constant."},
            {"word": "module", "meaning": "模块", "example": "Import a module."},
            {"word": "package", "meaning": "包", "example": "Install a package."},
            {"word": "interface", "meaning": "接口", "example": "Define interface."},
            {"word": "abstract", "meaning": "抽象", "example": "Abstract class."},
            {"word": "parameter", "meaning": "参数", "example": "Pass the parameter."},
            {"word": "argument", "meaning": "实参", "example": "The argument is passed."},
            {"word": "return", "meaning": "返回", "example": "Return the value."},
            {"word": "boolean", "meaning": "布尔值", "example": "True or false boolean."},
            {"word": "string", "meaning": "字符串", "example": "String manipulation."},
            {"word": "integer", "meaning": "整数", "example": "An integer number."},
            {"word": "float", "meaning": "浮点数", "example": "Float point number."},
            {"word": "condition", "meaning": "条件", "example": "If condition is true."},
            {"word": "operator", "meaning": "运算符", "example": "Arithmetic operator."},
            {"word": "statement", "meaning": "语句", "example": "A statement ends with semicolon."},
            {"word": "expression", "meaning": "表达式", "example": "A valid expression."},
            # 数据结构
            {"word": "stack", "meaning": "栈", "example": "Stack follows LIFO."},
            {"word": "queue", "meaning": "队列", "example": "Queue follows FIFO."},
            {"word": "linked list", "meaning": "链表", "example": "Singly linked list."},
            {"word": "tree", "meaning": "树", "example": "Binary tree structure."},
            {"word": "node", "meaning": "节点", "example": "Tree node."},
            {"word": "graph", "meaning": "图", "example": "Graph data structure."},
            {"word": "vertex", "meaning": "顶点", "example": "Graph vertex."},
            {"word": "edge", "meaning": "边", "example": "Edge between vertices."},
            {"word": "hash table", "meaning": "哈希表", "example": "Hash table lookup."},
            {"word": "heap", "meaning": "堆", "example": "Min-heap structure."},
            {"word": "pointer", "meaning": "指针", "example": "Pointer to memory."},
            {"word": "reference", "meaning": "引用", "example": "Pass by reference."},
            # 设计模式/架构
            {"word": "singleton", "meaning": "单例模式", "example": "Singleton pattern."},
            {"word": "factory", "meaning": "工厂模式", "example": "Factory method."},
            {"word": "observer", "meaning": "观察者模式", "example": "Observer pattern."},
            {"word": "strategy", "meaning": "策略模式", "example": "Strategy pattern."},
            {"word": "decorator", "meaning": "装饰器模式", "example": "Decorator pattern."},
            {"word": "middleware", "meaning": "中间件", "example": "API middleware."},
            {"word": "cache", "meaning": "缓存", "example": "Use cache to improve performance."},
            {"word": "session", "meaning": "会话", "example": "User session management."},
            {"word": "token", "meaning": "令牌", "example": "Access token."},
            {"word": "authentication", "meaning": "认证", "example": "User authentication."},
            {"word": "authorization", "meaning": "授权", "example": "Role-based authorization."},
            # 网络/数据库
            {"word": "protocol", "meaning": "协议", "example": "HTTP protocol."},
            {"word": "endpoint", "meaning": "端点", "example": "API endpoint."},
            {"word": "request", "meaning": "请求", "example": "Send a request."},
            {"word": "response", "meaning": "响应", "example": "HTTP response."},
            {"word": "header", "meaning": "请求头", "example": "Request header."},
            {"word": "payload", "meaning": "载荷", "example": "JSON payload."},
            {"word": "query", "meaning": "查询", "example": "Database query."},
            {"word": "index", "meaning": "索引", "example": "Database index."},
            {"word": "transaction", "meaning": "事务", "example": "Begin transaction."},
            {"word": "schema", "meaning": "模式", "example": "Database schema."},
            {"word": "primary key", "meaning": "主键", "example": "Primary key constraint."},
            {"word": "foreign key", "meaning": "外键", "example": "Foreign key relationship."},
            # Git/开发工具
            {"word": "repository", "meaning": "仓库", "example": "Git repository."},
            {"word": "branch", "meaning": "分支", "example": "Create a new branch."},
            {"word": "commit", "meaning": "提交", "example": "Git commit message."},
            {"word": "merge", "meaning": "合并", "example": "Merge branches."},
            {"word": "rebase", "meaning": "变基", "example": "Git rebase."},
            {"word": "conflict", "meaning": "冲突", "example": "Merge conflict."},
            {"word": "pull", "meaning": "拉取", "example": "Pull latest changes."},
            {"word": "push", "meaning": "推送", "example": "Push to remote."},
            {"word": "clone", "meaning": "克隆", "example": "Clone the repository."},
            {"word": "fork", "meaning": "复刻", "example": "Fork a repository."},
            # 考研核心词汇
            {"word": "concurrent", "meaning": "并发的", "example": "Concurrent programming."},
            {"word": "parallel", "meaning": "并行的", "example": "Parallel computing."},
            {"word": "synchronize", "meaning": "同步", "example": "Synchronize threads."},
            {"word": "thread", "meaning": "线程", "example": "Multi-thread processing."},
            {"word": "process", "meaning": "进程", "example": "Child process."},
            {"word": "deadlock", "meaning": "死锁", "example": "Avoid deadlock."},
            {"word": "semaphore", "meaning": "信号量", "example": "Semaphore synchronization."},
            {"word": "mutex", "meaning": "互斥锁", "example": "Mutex lock."},
            {"word": "optimize", "meaning": "优化", "example": "Optimize performance."},
            {"word": "complexity", "meaning": "复杂度", "example": "Time complexity."},
            {"word": "iteration", "meaning": "迭代", "example": "Iterate over list."},
            {"word": "encapsulation", "meaning": "封装", "example": "Data encapsulation."},
            {"word": "polymorphism", "meaning": "多态", "example": "Object polymorphism."},
            {"word": "overload", "meaning": "重载", "example": "Method overloading."},
            {"word": "override", "meaning": "重写", "example": "Method overriding."},
            {"word": "abstraction", "meaning": "抽象", "example": "Data abstraction."},
            {"word": "coupling", "meaning": "耦合", "example": "Reduce coupling."},
            {"word": "cohesion", "meaning": "内聚", "example": "High cohesion."},
            {"word": "refactor", "meaning": "重构", "example": "Code refactoring."},
            {"word": "technical debt", "meaning": "技术债务", "example": "Pay off technical debt."},
        ]
        with open(WORDS_FILE, "w", encoding="utf-8") as f:
            json.dump(default_words, f, ensure_ascii=False, indent=2)

    if not RECORD_FILE.exists():
        with open(RECORD_FILE, "w", encoding="utf-8") as f:
            json.dump({}, f)


def load_words():
    """加载单词库"""
    with open(WORDS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def load_records():
    """加载学习记录"""
    with open(RECORD_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_records(records):
    """保存学习记录"""
    with open(RECORD_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


def get_review_words(words, records):
    """获取需要复习的单词"""
    now = datetime.now()
    review_words = []

    for word in words:
        word_key = word["word"]
        if word_key not in records:
            review_words.append((word, 0))  # 新词
        else:
            record = records[word_key]
            next_review = datetime.fromisoformat(record["next_review"])
            if now >= next_review:
                review_words.append((word, record["level"]))

    return review_words


def show_word(word_data, show_answer=False):
    """显示单词卡"""
    print("\n" + "=" * 40)
    print(f"  单词: {word_data['word']}")
    if show_answer:
        print(f"  释义: {word_data['meaning']}")
        print(f"  例句: {word_data['example']}")
    else:
        print("  [按回车看答案]")
    print("=" * 40)


def update_record(records, word_key, known):
    """更新学习记录"""
    now = datetime.now()

    if word_key not in records:
        records[word_key] = {"level": 0, "next_review": now.isoformat(), "history": []}

    record = records[word_key]
    record["history"].append({"time": now.isoformat(), "known": known})

    if known:
        # 认识：间隔增长 (1天 -> 2天 -> 4天 -> 7天 -> 15天)
        intervals = [1, 2, 4, 7, 15]
        next_level = min(record["level"] + 1, len(intervals) - 1)
        interval = intervals[next_level]
        record["level"] = next_level
    else:
        # 不认识：从头开始
        record["level"] = 0
        interval = 1

    record["next_review"] = (now + timedelta(days=interval)).isoformat()


def show_stats(records, words):
    """显示学习统计"""
    total = len(words)
    learned = len(records)
    mastered = sum(1 for r in records.values() if r["level"] >= 4)
    now = datetime.now()

    to_review = sum(1 for r in records.values()
                   if datetime.fromisoformat(r["next_review"]) <= now)

    print("\n📊 学习统计")
    print("-" * 30)
    print(f"  单词总数: {total}")
    print(f"  已学习: {learned}")
    print(f"  已掌握: {mastered}")
    print(f"  待复习: {to_review}")


def add_word():
    """添加新单词"""
    print("\n📝 添加新单词")
    word = input("  单词: ").strip()
    meaning = input("  释义: ").strip()
    example = input("  例句: ").strip()

    if not word or not meaning:
        print("  单词和释义不能为空")
        return

    words = load_words()
    if any(w["word"] == word for w in words):
        print("  单词已存在")
        return

    words.append({"word": word, "meaning": meaning, "example": example})
    with open(WORDS_FILE, "w", encoding="utf-8") as f:
        json.dump(words, f, ensure_ascii=False, indent=2)
    print(f"  ✓ 已添加: {word}")


def study_session():
    """学习环节"""
    init_data()
    words = load_words()
    records = load_records()

    review_words = get_review_words(words, records)

    if not review_words:
        print("\n🎉 太棒了！今天没有需要复习的单词了！")
        return

    random.shuffle(review_words)

    print(f"\n📚 本次学习 {len(review_words)} 个单词")

    for i, (word_data, level) in enumerate(review_words[:10], 1):
        print(f"\n[{i}/{min(10, len(review_words))}]")
        show_word(word_data, show_answer=False)
        input()

        show_word(word_data, show_answer=True)
        known = input("  认识吗？(y/n): ").strip().lower() in ["y", "yes", "是"]

        records[word_data["word"]] = {} if word_data["word"] not in records else records[word_data["word"]]
        update_record(records, word_data["word"], known)
        save_records(records)

        print(f"  ✓ {'已掌握' if known else '稍后复习'}")

    show_stats(records, words)


def main():
    """主菜单"""
    init_data()

    while True:
        print("\n🎴 背单词小工具")
        print("-" * 30)
        print("  1. 开始学习")
        print("  2. 查看统计")
        print("  3. 添加单词")
        print("  4. 查看所有单词")
        print("  0. 退出")
        print("-" * 30)

        choice = input("\n请选择: ").strip()

        if choice == "1":
            study_session()
        elif choice == "2":
            words = load_words()
            records = load_records()
            show_stats(records, words)
        elif choice == "3":
            add_word()
        elif choice == "4":
            words = load_words()
            print("\n📖 单词库")
            for w in words:
                print(f"  {w['word']} - {w['meaning']}")
        elif choice == "0":
            print("\n👋 再见，学习愉快！")
            break
        else:
            print("  无效选择，请重试")


if __name__ == "__main__":
    main()
