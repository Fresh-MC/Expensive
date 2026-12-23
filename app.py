from flask import Flask, request, redirect

app = Flask(__name__)
expenses = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        amount_str = request.form.get("amount", "").strip()
        category = request.form.get("category", "General").strip()
        if title and amount_str:
            try:
                amount = float(amount_str)
                expenses.append({"title": title, "amount": amount, "category": category})
            except ValueError:
                pass
        return redirect("/")

    total = sum(item["amount"] for item in expenses)
    rows = "".join(
        f"<tr><td>{item['title']}</td><td>{item['category']}</td><td>{item['amount']:.2f}</td></tr>"
        for item in expenses
    )

    return f"""
    <html>
      <head><title>Expense Tracker - {total:.2f}</title></head>
      <body style='font-family:Arial; margin:40px'>
        <h1>Namma Family Expense Total Tracker - {total:.2f} </h1>
        <h2>Add New Expense</h2>
        <form method='post'>
          <input name='title' placeholder='Expense name' required>
          <input name='amount' type='number' step='0.01' placeholder='Amount' required>
          <input name='category' placeholder='Category (e.g., Food)'>
          <button type='submit'>Add Expense</button>
        </form>
        <h2>Expenses</h2>
        <table border='1' cellpadding='8' cellspacing='0'>
          <tr><th>Item</th><th>Category</th><th>Amount</th></tr>
          {rows}
        </table>
        <h3>Total Spent: {total:.2f}</h3>
      </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)