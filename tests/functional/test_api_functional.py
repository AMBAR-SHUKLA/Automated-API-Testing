"""
Functional Tests - Validate that core API endpoints behave as expected.

These tests verify response structure, status codes, and data integrity
for the primary API resources.
"""

import pytest


@pytest.mark.functional
class TestPostsEndpoint:
    """Functional validation for /posts endpoint."""

    def test_get_all_posts_returns_200(self, api_client):
        """GET /posts should return HTTP 200."""
        response = api_client.get("/posts")
        assert response.status_code == 200

    def test_get_all_posts_returns_list(self, api_client):
        """GET /posts should return a non-empty list."""
        response = api_client.get("/posts")
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_post_has_required_fields(self, api_client):
        """Each post object must contain userId, id, title, and body."""
        response = api_client.get("/posts")
        posts = response.json()
        required_fields = {"userId", "id", "title", "body"}
        for post in posts[:5]:  # Spot-check first 5
            assert required_fields.issubset(post.keys()), (
                f"Post missing fields: {required_fields - post.keys()}"
            )

    def test_get_single_post_returns_200(self, api_client, sample_post_id):
        """GET /posts/{id} should return HTTP 200 for a valid ID."""
        response = api_client.get(f"/posts/{sample_post_id}")
        assert response.status_code == 200

    def test_get_single_post_returns_correct_id(self, api_client, sample_post_id):
        """GET /posts/{id} should return the post with the requested ID."""
        response = api_client.get(f"/posts/{sample_post_id}")
        post = response.json()
        assert post["id"] == sample_post_id

    def test_get_nonexistent_post_returns_404(self, api_client):
        """GET /posts/{id} should return 404 for a non-existent post."""
        response = api_client.get("/posts/99999")
        assert response.status_code == 404

    def test_create_post_returns_201(self, api_client):
        """POST /posts should return HTTP 201 on successful creation."""
        payload = {"title": "Test Post", "body": "Test body", "userId": 1}
        response = api_client.post("/posts", data=payload)
        assert response.status_code == 201

    def test_create_post_returns_created_object(self, api_client):
        """POST /posts response should include submitted fields and a new ID."""
        payload = {"title": "My Title", "body": "My body", "userId": 1}
        response = api_client.post("/posts", data=payload)
        created = response.json()
        assert created["title"] == payload["title"]
        assert created["body"] == payload["body"]
        assert "id" in created


@pytest.mark.functional
class TestUsersEndpoint:
    """Functional validation for /users endpoint."""

    def test_get_all_users_returns_200(self, api_client):
        """GET /users should return HTTP 200."""
        response = api_client.get("/users")
        assert response.status_code == 200

    def test_get_user_has_contact_info(self, api_client, sample_user_id):
        """Each user should include name, email, and address."""
        response = api_client.get(f"/users/{sample_user_id}")
        user = response.json()
        assert "name" in user
        assert "email" in user
        assert "address" in user

    def test_user_email_contains_at_symbol(self, api_client):
        """All user email fields should be valid-looking emails."""
        response = api_client.get("/users")
        users = response.json()
        for user in users:
            assert "@" in user["email"], f"Invalid email for user {user['id']}: {user['email']}"
