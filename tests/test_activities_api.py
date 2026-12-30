from src.app import activities


ACTIVITY_NAME = "Chess Club"
PARTICIPANT_EMAIL = "test.student@mergington.edu"


def test_get_activities_returns_seeded_activities(client):
    # Arrange
    expected_activities = activities.copy()

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.json() == expected_activities


def test_signup_adds_participant_and_returns_message(client):
    # Arrange
    activity = activities[ACTIVITY_NAME]

    # Act
    response = client.post(
        f"/activities/{ACTIVITY_NAME}/signup",
        params={"email": PARTICIPANT_EMAIL},
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {
        "message": f"Signed up {PARTICIPANT_EMAIL} for {ACTIVITY_NAME}"
    }
    assert PARTICIPANT_EMAIL in activity["participants"]


def test_signup_rejects_duplicate_participant(client):
    # Arrange
    existing_email = activities[ACTIVITY_NAME]["participants"][0]

    # Act
    response = client.post(
        f"/activities/{ACTIVITY_NAME}/signup",
        params={"email": existing_email},
    )

    # Assert
    assert response.status_code == 400
    assert response.json() == {
        "detail": "Student already signed up for this activity"
    }
    assert activities[ACTIVITY_NAME]["participants"].count(existing_email) == 1


def test_signup_rejects_unknown_activity(client):
    # Arrange
    unknown_activity = "Unknown Activity"

    # Act
    response = client.post(
        f"/activities/{unknown_activity}/signup",
        params={"email": PARTICIPANT_EMAIL},
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}


def test_unregister_removes_participant_and_returns_message(client):
    # Arrange
    existing_email = activities[ACTIVITY_NAME]["participants"][0]

    # Act
    response = client.delete(
        f"/activities/{ACTIVITY_NAME}/participants",
        params={"email": existing_email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {
        "message": f"Unregistered {existing_email} from {ACTIVITY_NAME}"
    }
    assert existing_email not in activities[ACTIVITY_NAME]["participants"]


def test_unregister_rejects_unknown_participant(client):
    # Arrange
    unknown_email = "unknown.student@mergington.edu"

    # Act
    response = client.delete(
        f"/activities/{ACTIVITY_NAME}/participants",
        params={"email": unknown_email},
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {
        "detail": "Student not registered for this activity"
    }


def test_unregister_rejects_unknown_activity(client):
    # Arrange
    unknown_activity = "Unknown Activity"

    # Act
    response = client.delete(
        f"/activities/{unknown_activity}/participants",
        params={"email": PARTICIPANT_EMAIL},
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}
