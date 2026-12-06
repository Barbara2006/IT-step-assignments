import pytest

from password import User, password_validator


@pytest.fixture
def user():
    return User("Barbare", "Abuashvili", 21, "barbare21", "Xk9!mPqz")


@pytest.fixture
def password(user):
    return user.password


def check(user, new_password):
    user.password = new_password
    return password_validator(user)


def test_fixture_returns_user_password(user, password):
    assert password == user.password


def test_valid_password(user, password):
    assert password_validator(user) is True


def test_valid_password_with_different_special_character(user):
    assert check(user, "Xk9@mPqz") is True


def test_valid_long_password(user):
    assert check(user, "Xk9!mPqzWvTyUb7#") is True


def test_valid_password_exactly_eight_characters(user):
    assert check(user, "aB3$dEfG") is True


def test_too_short_password(user):
    assert check(user, "aB3$dE") is False


def test_seven_characters_password(user):
    assert check(user, "aB3$dEf") is False


def test_empty_password(user):
    assert check(user, "") is False


def test_none_password(user):
    assert check(user, None) is False


def test_integer_password(user):
    assert check(user, 12345678) is False


def test_no_uppercase(user):
    assert check(user, "xk9!mpqz") is False


def test_no_lowercase(user):
    assert check(user, "XK9!MPQZ") is False


def test_no_digit(user):
    assert check(user, "Xkj!mPqz") is False


def test_no_special_character(user):
    assert check(user, "Xk9wmPqz") is False


def test_unsupported_special_character(user):
    assert check(user, "Xk9-mPqz") is False


def test_underscore_is_not_allowed_special_character(user):
    assert check(user, "Xk9_mPqz") is False


def test_only_digits(user):
    assert check(user, "12345678") is False


def test_only_letters(user):
    assert check(user, "abcdEFGH") is False


def test_only_special_characters(user):
    assert check(user, "!@#$%^&*") is False


def test_character_repeated_three_times(user):
    assert check(user, "Xk9!mPqzzz") is False


def test_digit_repeated_three_times(user):
    assert check(user, "Xk9!mP7q7z7") is False


def test_special_character_repeated_three_times(user):
    assert check(user, "Xk9!mP!q!z") is False


def test_character_repeated_twice_is_allowed(user):
    assert check(user, "Xk9!mPqzz") is True


def test_non_adjacent_character_repeated_three_times(user):
    assert check(user, "aB3$aEfGa") is False


def test_name_in_password(user):
    assert check(user, "Barbare9!Xk") is False


def test_name_in_password_different_case(user):
    assert check(user, "bArBaRe9!Xk") is False


def test_lastname_in_password(user):
    assert check(user, "Abuashvili9!") is False


def test_lastname_in_password_lowercase(user):
    assert check(user, "abuashvili9!K") is False


def test_age_in_password(user):
    assert check(user, "Xk21!mPqz") is False


def test_age_in_password_at_the_end(user):
    assert check(user, "Xk!mPqzw21") is False


def test_partial_age_is_allowed(user):
    assert check(user, "Xk2!mPqz") is True


def test_other_user_with_different_data(user):
    other = User("Nino", "Beridze", 30, "nino30", "Xk9!mPqz")
    assert password_validator(other) is True


def test_other_user_age_in_password():
    other = User("Nino", "Beridze", 30, "nino30", "Xk30!mPqz")
    assert password_validator(other) is False


def test_other_user_name_in_password():
    other = User("Nino", "Beridze", 30, "nino30", "Nino9!xKq")
    assert password_validator(other) is False


def test_other_user_lastname_in_password():
    other = User("Nino", "Beridze", 30, "nino30", "Beridze9!K")
    assert password_validator(other) is False


def test_username_is_not_checked(user):
    user.username = "Xk9!mPqz"
    assert password_validator(user) is True


@pytest.mark.parametrize(
    "candidate",
    ["Zq7#Lp2w", "Hy4$Rt8n", "Mv5%Ck1d", "Jf6^Xb3g"],
)
def test_multiple_valid_passwords(user, candidate):
    assert check(user, candidate) is True


@pytest.mark.parametrize(
    "candidate",
    ["sh1A!", "nouppercase1!", "NOLOWERCASE1!", "NoDigits!!x", "NoSpecial12Ab"],
)
def test_multiple_invalid_passwords(user, candidate):
    assert check(user, candidate) is False
