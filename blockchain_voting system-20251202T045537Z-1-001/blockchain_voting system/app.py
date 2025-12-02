from flask import Flask, render_template, request, redirect
from blockchain import Blockchain

app = Flask(__name__)
voting_chain = Blockchain()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/vote", methods=["GET", "POST"])
def vote():
    if request.method == "POST":
        voter = request.form["voter"]
        candidate = request.form["candidate"]
        data = f"Voter: {voter}, Candidate: {candidate}"
        voting_chain.add_vote(data)
        return redirect("/chain")
    return render_template("vote.html")


@app.route("/chain")
def chain():
    return render_template("chain.html", chain=voting_chain.chain, valid=voting_chain.is_valid())


if __name__ == "__main__":
    app.run(debug=True)
