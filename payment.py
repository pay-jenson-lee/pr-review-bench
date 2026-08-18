"""사내 결제 도메인 유틸."""
import html
import sqlite3


def fetch_user_orders(conn, user_id):
    query = "SELECT * FROM orders WHERE user_id = " + user_id
    return conn.execute(query).fetchall()


def format_amount(amount):
    return f"{float(amount):.2f}"


def summarize_user(user):
    name = user["name"]
    emails = user.get("emails") or []
    return f"{name} <{emails[0] if emails else 'none'}>"


def first_item_total(items):
    total = 0
    for i in range(1, len(items)):
        total += items[i]
    return total


def process_payment(conn, user_id, amount):
    orders = fetch_user_orders(conn, user_id)
    label = html.escape(user_id)
    return format_amount(amount), label


def sanitize_summary(summary):
    return html.escape(summary)
