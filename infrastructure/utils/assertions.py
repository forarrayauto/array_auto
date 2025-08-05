import logging
import pytest
from typing import Optional, Union, Any


class Assertion:
    def __init__(
        self,
        logger: Optional[Union[logging.Logger, logging.LoggerAdapter]] = None,
    ) -> None:
        self.logger = logger or logging.getLogger(__name__)

    def assert_equal(
        self, actual_value: Any, expected_value: Any, error_message: str = ""
    ) -> None:
        self.logger.debug(
            f"{repr(actual_value)} with expected={repr(expected_value)}"
        )

        if actual_value != expected_value:
            full_error_message = (
                f"{error_message}\n" if error_message else ""
            ) + (
                f"Failed\n"
                f"Expected: {repr(expected_value)}\n"
                f"Actual  : {repr(actual_value)}"
            )

            self.logger.error(full_error_message)
            pytest.fail(full_error_message)

        self.logger.info("Assertion Passed: Values are equal")

    def assert_not_equal(
        self, actual_value: Any, expected_value: Any, error_message: str = ""
    ) -> None:
        self.logger.debug(
            f"{repr(actual_value)} with expected={repr(expected_value)}"
        )

        if actual_value == expected_value:
            full_error_message = (
                f"{error_message}\n" if error_message else ""
            ) + (
                f"Failed\n"
                f"Expected: {repr(expected_value)}\n"
                f"Actual  : {repr(actual_value)}"
            )

            self.logger.error(full_error_message)
            pytest.fail(full_error_message)

        self.logger.info("Assertion Passed: Values are not equal")

    def assert_true(self, condition: Any, error_message: str = "") -> None:
        
        self.logger.debug(
            f"Checking condition={repr(condition)}"
        )

        if not condition:
            full_error_message = (
                f"{error_message}\n" if error_message else ""
            ) + "Failed: Condition is not True"
            self.logger.error(full_error_message)
            pytest.fail(full_error_message)

        self.logger.info("True")

    def assert_false(self, condition: Any, error_message: str = "") -> None:
        self.logger.debug(
            f"Checking condition={repr(condition)}"
        )

        if condition:
            full_error_message = (
                f"{error_message}\n" if error_message else ""
            ) + "Failed: Condition is not False"
            self.logger.error(full_error_message)
            pytest.fail(full_error_message)

        self.logger.info("Assertion Passed: Condition is False")

    def assert_in(
        self, member: Any, container: Any, error_message: str = ""
    ) -> None:
        self.logger.debug(
            f"if {repr(member)} in {repr(container)}"
        )

        if member not in container:
            full_error_message = (
                (f"{error_message}\n" if error_message else "")
                + f"Failed: {repr(member)} not found in {repr(container)}"
            )
            self.logger.error(full_error_message)
            pytest.fail(full_error_message)

        self.logger.info(
            f"Assertion: {repr(member)} is in {repr(container)}"
        )

    def assert_not_in(
        self, member: Any, container: Any, error_message: str = ""
    ) -> None:
        
        self.logger.debug(
            f"if {repr(member)} not in {repr(container)}"
        )

        if member in container:
            full_error_message = (
                (f"{error_message}\n" if error_message else "")
                + f"Failed: {repr(member)} unexpectedly found in {repr(container)}"
            )
            self.logger.error(full_error_message)
            pytest.fail(full_error_message)

        self.logger.info(
            f"Passed: {repr(member)} is not in {repr(container)}"
        )

    def assert_is_none(self, value: Any, error_message: str = "") -> None:
        self.logger.debug(
            f"Checking if value is None: {repr(value)}"
        )

        if value is not None:
            full_error_message = (
                f"{error_message}\n" if error_message else ""
            ) + f"Assertion Failed: Expected None but got {repr(value)}"
            self.logger.error(full_error_message)
            pytest.fail(full_error_message)

        self.logger.info("Assertion Passed: Value is None")

    def assert_is_not_none(self, value: Any, error_message: str = "") -> None:
        self.logger.debug(
            f"Checking if value is not None: {repr(value)}"
        )

        if value is None:
            full_error_message = (
                f"{error_message}\n" if error_message else ""
            ) + "Assertion Failed: Value is unexpectedly None"
            self.logger.error(full_error_message)
            pytest.fail(full_error_message)

        self.logger.info("Value is not None")
