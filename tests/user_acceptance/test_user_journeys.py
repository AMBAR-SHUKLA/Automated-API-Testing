"""
User Acceptance Tests - Validate behaviors from the end-user's perspective.

These tests simulate realistic user journeys and verify that the system
behaves as a real user would expect, not just as the spec defines.
"""

import pytest


@pytest.mark.user_acceptance
class TestUserJourney:
    """
    End-to-end user journeys through the API.

    Each test class represents a complete user story or workflow,
    written to reflect what a user actually wants to accomplish.
    """

    def test_user_can_browse_all_posts(self, api_client):
        """
        As a user, I want to see all posts so I can browse available content.

        Expected: The feed loads successfully with readable post data.
        """
        response = api_client.get("/posts")

        assert response.status_code == 200, "User cannot load the posts feed"
        posts = response.json()
        assert len(posts) > 0, "User sees an empty posts feed — no content available"

        # Posts should have human-readable content
        for post in posts[:3]:
            assert len(post["title"]) > 0, "User sees a post with an empty title"
            assert len(post["body"]) > 0, "User sees a post with no content"

    def test_user_can_read_a_specific_post(self, api_client, sample_post_id):
        """
        As a user, I want to open a specific post and read its full content.

        Expected: The post loads with a title and body text.
        """
        response = api_client.get(f"/posts/{sample_post_id}")

        assert response.status_code == 200, f"User cannot open post #{sample_post_id}"
        post = response.json()
        assert post["title"], "Post opened but title is missing"
        assert post["body"], "Post opened but content body is missing"

    def test_user_sees_error_for_invalid_post(self, api_client):
        """
        As a user, if I navigate to a post that doesn't exist,
        I should get a clear not-found response, not a server error.

        Expected: 404 (not found), not 500 (server crash).
        """
        response = api_client.get("/posts/999999")

        assert response.status_code == 404, (
            f"Expected a 'not found' response but got {response.status_code}. "
            "Users may be seeing a broken page or server error."
        )

    def test_user_can_see_comments_on_a_post(self, api_client, sample_post_id):
        """
        As a user, I want to read comments on a post to see community discussion.

        Expected: Comments load for the post, each with author email and body text.
        """
        response = api_client.get(f"/comments?postId={sample_post_id}")

        assert response.status_code == 200, "Comments section failed to load"
        comments = response.json()
        assert len(comments) > 0, f"No comments found for post #{sample_post_id}"

        for comment in comments:
            assert comment.get("email"), "A comment is missing the author's email"
            assert comment.get("body"), "A comment has no content body"

    def test_user_can_create_a_new_post(self, api_client):
        """
        As a user, I want to publish a new post so my content is shared.

        Expected: Post is created, confirmed with a new ID in the response.
        """
        new_post = {
            "title": "My First Post",
            "body": "This is the content of my first post.",
            "userId": 1,
        }
        response = api_client.post("/posts", data=new_post)

        assert response.status_code == 201, "User's post failed to publish"
        created = response.json()
        assert "id" in created, "Post was submitted but no confirmation ID was returned"
        assert created["title"] == new_post["title"], (
            "Published post title doesn't match what the user typed"
        )

    def test_user_can_view_their_profile(self, api_client, sample_user_id):
        """
        As a user, I want to view my profile page with my contact information.

        Expected: Profile loads with name, email, and address visible.
        """
        response = api_client.get(f"/users/{sample_user_id}")

        assert response.status_code == 200, "User cannot load their profile page"
        user = response.json()
        assert user.get("name"), "Profile page is missing user's name"
        assert user.get("email"), "Profile page is missing user's email"
        assert user.get("address"), "Profile page is missing user's address"

    def test_user_can_see_all_posts_by_one_author(self, api_client, sample_user_id):
        """
        As a user, I want to click on an author's name and see all their posts.

        Expected: Filtering by userId returns only that author's posts.
        """
        response = api_client.get(f"/posts?userId={sample_user_id}")

        assert response.status_code == 200, "Could not filter posts by author"
        posts = response.json()
        assert len(posts) > 0, f"No posts found for author #{sample_user_id}"

        non_matching = [p for p in posts if p["userId"] != sample_user_id]
        assert len(non_matching) == 0, (
            f"Author filter is broken — {len(non_matching)} posts from other authors "
            f"appeared in the results for user #{sample_user_id}"
        )
