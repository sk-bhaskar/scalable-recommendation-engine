from app.data.loader import load_items, load_interactions


def get_personalized_recommendations(user_id: int, top_n: int = 5):
    interactions = load_interactions()
    items = load_items()

    # If user not found, return fallback recommendations
    if user_id not in interactions["user_id"].values:
        return get_fallback_recommendations(top_n)

    # Items already watched/rated by the target user
    watched_items = set(
        interactions[interactions["user_id"] == user_id]["item_id"].tolist()
    )

    # Ratings of the target user
    user_ratings = interactions[interactions["user_id"] == user_id][["item_id", "rating"]]

    # Merge other users' ratings with target user's ratings on common items
    merged = interactions.merge(
        user_ratings,
        on="item_id",
        suffixes=("_other", "_target")
    )

    # Remove the target user's own rows
    merged = merged[merged["user_id"] != user_id]

    if merged.empty:
        return get_fallback_recommendations(top_n)

    # Similarity score based on rating closeness
    merged["rating_diff"] = abs(merged["rating_other"] - merged["rating_target"])
    merged["similarity_score"] = 5 - merged["rating_diff"]

    # Aggregate similarity per similar user
    similar_users = (
        merged.groupby("user_id")["similarity_score"]
        .sum()
        .reset_index()
        .sort_values(by="similarity_score", ascending=False)
    )

    top_similar_users = similar_users["user_id"].head(3).tolist()

    # Movies liked by similar users but not watched by target user
    candidate_movies = interactions[
        (interactions["user_id"].isin(top_similar_users)) &
        (~interactions["item_id"].isin(watched_items))
    ]

    if candidate_movies.empty:
        return get_fallback_recommendations(top_n)

    # Rank candidate movies by average rating
    recommended = (
        candidate_movies.groupby("item_id")["rating"]
        .mean()
        .reset_index()
        .sort_values(by="rating", ascending=False)
        .head(top_n)
    )

    result = recommended.merge(items, on="item_id", how="left")
    return result[["item_id", "title", "genre"]].to_dict(orient="records")


def get_fallback_recommendations(top_n: int = 5):
    interactions = load_interactions()
    items = load_items()

    popular_items = (
        interactions.groupby("item_id")["rating"]
        .mean()
        .reset_index()
        .sort_values(by="rating", ascending=False)
        .head(top_n)
    )

    result = popular_items.merge(items, on="item_id", how="left")
    return result[["item_id", "title", "genre"]].to_dict(orient="records")