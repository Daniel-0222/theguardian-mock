from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    jsonify,
    abort,
)
from data import DataStore

app = Flask(__name__)
app.config["SECRET_KEY"] = "guardian-mock-secret-key"

store = DataStore()

VALID_SECTIONS = [
    "world",
    "sport",
    "opinion",
    "culture",
    "lifestyle",
    "uk-news",
    "politics",
    "environment",
    "science",
    "technology",
    "football",
    "cricket",
    "film",
    "music",
    "books",
    "food",
    "health",
    "travel",
]

ITEMS_PER_PAGE = 20


# --------------------------------------------------------------------------
# PUBLIC ROUTES
# --------------------------------------------------------------------------


@app.route("/")
def homepage():
    hero_article = store.get_hero_article()
    headlines = store.get_headlines(limit=5)
    section_blocks = {}
    for section in ["world", "sport", "opinion", "culture", "lifestyle", "uk-news"]:
        section_blocks[section] = store.get_articles_by_section(section, limit=4)
    most_viewed = store.get_most_viewed(limit=10)
    return render_template(
        "homepage.html",
        hero_article=hero_article,
        headlines=headlines,
        section_blocks=section_blocks,
        most_viewed=most_viewed,
        sections=VALID_SECTIONS,
    )


@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    section_filter = request.args.get("section", "").strip()
    page = request.args.get("page", 1, type=int)
    if page < 1:
        page = 1

    results, total_count = store.search_articles(
        query=query,
        section=section_filter if section_filter else None,
        page=page,
        per_page=ITEMS_PER_PAGE,
    )
    return render_template(
        "search.html",
        query=query,
        results=results,
        total_count=total_count,
        page=page,
        per_page=ITEMS_PER_PAGE,
        section_filter=section_filter,
        sections=VALID_SECTIONS,
    )


@app.route("/article/<article_id>")
def article_detail(article_id):
    article = store.get_article(article_id)
    if not article:
        abort(404)
    comments = store.get_comments_for_article(article_id)
    related_articles = store.get_related_articles(article_id, limit=4)
    return render_template(
        "article.html",
        article=article,
        comments=comments,
        related_articles=related_articles,
        sections=VALID_SECTIONS,
    )


@app.route("/live/<article_id>")
def live_blog(article_id):
    article = store.get_article(article_id)
    if not article:
        abort(404)
    return render_template(
        "live_blog.html",
        article=article,
        sections=VALID_SECTIONS,
    )


@app.route("/profile/<author_slug>")
def author_profile(author_slug):
    author = store.get_author(author_slug)
    if not author:
        abort(404)
    articles = store.get_articles_by_author(author_slug)
    return render_template(
        "author.html",
        author=author,
        articles=articles,
        sections=VALID_SECTIONS,
    )


@app.route("/topic/<tag>")
def topic_page(tag):
    articles = store.get_articles_by_tag(tag)
    return render_template(
        "topic.html",
        tag=tag,
        articles=articles,
        sections=VALID_SECTIONS,
    )


@app.route("/<section>")
def section_page(section):
    if section not in VALID_SECTIONS:
        abort(404)
    page = request.args.get("page", 1, type=int)
    if page < 1:
        page = 1
    articles = store.get_articles_by_section(section)
    total_count = len(articles)
    start = (page - 1) * ITEMS_PER_PAGE
    end = start + ITEMS_PER_PAGE
    paginated_articles = articles[start:end]
    section_info = store.get_section_info(section)
    return render_template(
        "section.html",
        section=section,
        section_info=section_info,
        articles=paginated_articles,
        page=page,
        per_page=ITEMS_PER_PAGE,
        total_count=total_count,
        sections=VALID_SECTIONS,
    )


@app.route("/<section>/<subsection>")
def subsection_page(section, subsection):
    if section not in VALID_SECTIONS:
        abort(404)
    page = request.args.get("page", 1, type=int)
    if page < 1:
        page = 1
    articles = store.get_articles_by_subsection(section, subsection)
    total_count = len(articles)
    start = (page - 1) * ITEMS_PER_PAGE
    end = start + ITEMS_PER_PAGE
    paginated_articles = articles[start:end]
    section_info = store.get_section_info(section)
    return render_template(
        "subsection.html",
        section=section,
        subsection=subsection,
        section_info=section_info,
        articles=paginated_articles,
        page=page,
        per_page=ITEMS_PER_PAGE,
        total_count=total_count,
        sections=VALID_SECTIONS,
    )


# --------------------------------------------------------------------------
# INTERACTIVE ROUTES
# --------------------------------------------------------------------------


@app.route("/article/<article_id>/comment", methods=["POST"])
def add_comment(article_id):
    article = store.get_article(article_id)
    if not article:
        abort(404)
    author_name = request.form.get("author_name", "").strip()
    body = request.form.get("body", "").strip()
    parent_id = request.form.get("parent_id", "").strip() or None

    if not author_name or not body:
        return redirect(url_for("article_detail", article_id=article_id))

    store.add_comment(
        article_id=article_id,
        author_name=author_name,
        body=body,
        parent_id=parent_id,
    )
    return redirect(url_for("article_detail", article_id=article_id))


@app.route(
    "/article/<article_id>/comment/<comment_id>/delete", methods=["POST"]
)
def delete_comment(article_id, comment_id):
    article = store.get_article(article_id)
    if not article:
        abort(404)
    store.delete_comment(comment_id)
    return redirect(url_for("article_detail", article_id=article_id))


# --------------------------------------------------------------------------
# ENV-SUPPORT ROUTES (hidden, for testing)
# --------------------------------------------------------------------------


@app.route("/env/reset", methods=["POST"])
def env_reset():
    store.reset()
    return jsonify({"status": "ok", "message": "Data reset to seed state"})


@app.route("/env/state", methods=["GET"])
def env_state():
    return jsonify(store.get_full_state())


@app.route("/env/articles", methods=["POST"])
def env_create_article():
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400
    article = store.create_article(data)
    return jsonify(article), 201


@app.route("/env/articles/<article_id>", methods=["DELETE"])
def env_delete_article(article_id):
    success = store.delete_article(article_id)
    if not success:
        return jsonify({"error": "Article not found"}), 404
    return jsonify({"status": "ok", "message": f"Article {article_id} deleted"})


@app.route("/env/comments", methods=["POST"])
def env_create_comment():
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400
    comment = store.create_comment(data)
    return jsonify(comment), 201


@app.route("/env/comments/<comment_id>", methods=["DELETE"])
def env_delete_comment(comment_id):
    success = store.delete_comment(comment_id)
    if not success:
        return jsonify({"error": "Comment not found"}), 404
    return jsonify({"status": "ok", "message": f"Comment {comment_id} deleted"})


# --------------------------------------------------------------------------
# ERROR HANDLERS
# --------------------------------------------------------------------------


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html", sections=VALID_SECTIONS), 404


@app.errorhandler(500)
def internal_server_error(e):
    return render_template("500.html", sections=VALID_SECTIONS), 500


# --------------------------------------------------------------------------
# ENTRY POINT
# --------------------------------------------------------------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
