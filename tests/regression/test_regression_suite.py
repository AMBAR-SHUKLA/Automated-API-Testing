"""
Regression Tests - Ensure existing features remain stable after changes.

These tests guard against previously working functionality breaking
due to new code changes or dependency updates.
"""

import pytest


@pytest.mark.regression
class TestPostsRegression:
    """Regression suite for /posts - guards against feature regressions."""

    def test_posts_count_is_stable(self, api_client):
        """The total number of posts should remain at the expected baseline."""
        response = api_client.get("/posts")
        posts = response.json()
        # Baseline: JSONPlaceholder returns 100 posts
        assert len(posts) == 100, (
            f"Post count regressed: expected 100, got {len(posts)}"
        )

    def test_post_id_field_is_integer(self, api_client):
        """Post IDs should always be integers, not strings or floats."""
        response = api_client.get("/posts")
        posts = response.json()
        for post in posts[:10]:
            assert isinstance(post["id"], int), (
                f"Post ID type regressed: expected int, got {type(post['id'])}"
            )

    def test_post_user_id_references_valid_user(self, api_client):
        """All userId values in posts should correspond to existing users."""
        users_response = api_client.get("/users")
        valid_user_ids = {u["id"] for u in users_response.json()}

        posts_response = api_client.get("/posts")
        for post in posts_response.json():
            assert post["userId"] in valid_user_ids, (
                f"Post {post['id']} references non-existent userId {post['userId']}"
            )

    def test_update_post_returns_200(self, api_client, sample_post_id):
        """PUT /posts/{id} should still return 200 - guards against endpoint removal."""
        payload = {"id": sample_post_id, "title": "Updated", "body": "Updated body", "userId": 1}
        response = api_client.put(f"/posts/{sample_post_id}", data=payload)
        assert response.status_code == 200

    def test_delete_post_returns_200(self, api_client, sample_post_id):
        """DELETE /posts/{id} should return 200 - guards against endpoint removal."""
        response = api_client.delete(f"/posts/{sample_post_id}")
        assert response.status_code == 200

    def test_response_content_type_is_json(self, api_client):
        """API should consistently return application/json content type."""
        response = api_client.get("/posts")
        assert "application/json" in response.headers.get("Content-Type", ""), (
            "Content-Type regression: response is no longer JSON"
        )


@pytest.mark.regression
class TestCommentsRegression:
    """Regression suite for /comments - ensures comment features stay intact."""

    def test_comments_endpoint_still_exists(self, api_client):
        """GET /comments should return 200 - guards against endpoint removal."""
        response = api_client.get("/comments")
        assert response.status_code == 200

    def test_comments_have_post_id(self, api_client):
        """Comments must always include a postId field linking to a post."""
        response = api_client.get("/comments")
        comments = response.json()
        for comment in comments[:10]:
            assert "postId" in comment, "Comment is missing postId field - regression detected"

    def test_filter_comments_by_post_id(self, api_client, sample_post_id):
        """GET /comments?postId={id} filtering should still work correctly."""
        response = api_client.get(f"/comments?postId={sample_post_id}")
        comments = response.json()
        assert all(c["postId"] == sample_post_id for c in comments), (
            "Comment filtering by postId regressed - wrong results returned"
        )
