from flask import Flask, request, jsonify
from db_model import DBSession, Lead
from sqlalchemy import or_
import graphene
from compliance import optout as optout_func, takedown, enforce_gdpr_ccpa

app = Flask(__name__)

@app.route("/api/leads", methods=["GET"])
def get_leads():
    email = request.args.get("email")
    q = DBSession.query(Lead)
    if email:
        q = q.filter(or_(Lead.email == email, Lead.normalized_email == email))
    results = [l.__dict__ for l in q.all()]
    for res in results:
        res.pop("_sa_instance_state", None)
    return jsonify(results)

@app.route("/api/lead/<lead_id>", methods=["GET"])
def get_lead(lead_id):
    l = DBSession.query(Lead).filter(Lead.id == lead_id).first()
    if l:
        res = l.__dict__
        res.pop("_sa_instance_state", None)
        return jsonify(res)
    return jsonify({"error": "not found"}), 404

@app.route("/api/optout", methods=["POST"])
def optout_api():
    data = request.json
    email = data.get("email")
    if not email:
        return jsonify({"error": "Missing email"}), 400
    optout_func(email)
    return jsonify({"status": "opted out"})

@app.route("/api/takedown", methods=["POST"])
def takedown_api():
    data = request.json
    email = data.get("email")
    if not email:
        return jsonify({"error": "Missing email"}), 400
    takedown(email)
    return jsonify({"status": "takedown processed"})

# --- GraphQL Example ---
class LeadType(graphene.ObjectType):
    id = graphene.String()
    email = graphene.String()
    snippet = graphene.String()
    enrichment = graphene.String()

class Query(graphene.ObjectType):
    leads = graphene.List(LeadType, email=graphene.String())

    def resolve_leads(self, info, email=None):
        q = DBSession.query(Lead)
        if email:
            q = q.filter(or_(Lead.email == email, Lead.normalized_email == email))
        return q.all()

schema = graphene.Schema(query=Query)

@app.route("/graphql", methods=["POST"])
def graphql_api():
    data = request.get_json()
    result = schema.execute(data.get("query"))
    return jsonify(result.data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
