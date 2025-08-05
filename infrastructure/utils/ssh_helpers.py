import paramiko
import pytest
import time
import logging
from typing import Optional, Union
from infrastructure.utils.decorators import Decorator
from tests.config.settings import JUMP_SERVER_CONFIG


class Ssh:

    def __init__(
        self,
        logger: Optional[Union[logging.Logger, logging.LoggerAdapter]] = None,
    ) -> None:
        self.logger = logger or logging.getLogger(__name__)
        self.client = None
        self.shell = None
        self.jump_client = None

    def connect_shell(
        self,
        hostname: str,
        username: str,
        password: str,
        port: int = 22,
        timeout: int = 10,
    ) -> None:
        self.logger.info(f"Connecting to {hostname}:{port} as {username}")
        self.client = paramiko.SSHClient()
        self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        try:
            self.client.connect(
                hostname=hostname,
                username=username,
                password=password,
                port=port,
                timeout=timeout,
            )
        except Exception as e:
            self.logger.error(f"SSH connection to {hostname} failed: {e}")
            pytest.fail(f"SSH connection failed: {e}")

        self.logger.info(f"to open SSH shell...")
        try:
            self.shell = self.client.invoke_shell()
            time.sleep(1)
            if not self.shell:
                self.logger.error(
                    "invoke_shell() returned None — unable to start shell session"
                )
                pytest.fail(
                    "invoke_shell() returned None — unable to start shell session"
                )
        except Exception as e:
            self.logger.error(
                f"Exception occurred while opening interactive shell: {e}"
            )
            pytest.fail(f"Failed to start shell session: {e}")

        self.logger.info("SSH interactive shell established.")

    @Decorator.use_jump_host(jump_config=JUMP_SERVER_CONFIG)
    def connect_shell_via_jump(
        self, hostname, username, password, port=22, timeout=10
    ):
        pass

    def send_command_in_shell(
        self,
        command: str,
        delay: float = 1.0,
        check: bool = True,
        full_output: bool = False,
        pagination_prompt: str = "More",
        max_pages: int = 10
    ) -> str:
        if not self.shell:
            pytest.fail("not established")

        self.logger.info(f"Sending command: {command}")
        self.shell.send(command + "\n")
        time.sleep(delay)

        output = ""
        result = self.shell.recv(100000).decode("utf-8")
        output += result
        self.logger.info(f"[Shell Output for '{command}']:\n{result}")

        if full_output:
            count = 0
            while pagination_prompt in result:
                if count > max_pages:
                    pytest.fail("Exceeded max pagination limit while reading CLI output.")
                self.shell.send(" ")
                time.sleep(delay)
                result = self.shell.recv(100000).decode("utf-8")
                output += result
                count += 1
                self.logger.debug(f"[Pagination {count}] More output:\n{result}")

        if check and self._is_invalid_command(output):
            self.logger.error(f"Invalid command detected: {command}")
            pytest.fail(
                f"Command failed:\n" f"{command}\n" f"Output:\n" f"{output}"
            )

        return output

    def _is_invalid_command(self, output: str) -> bool:
        invalid_patterns = [
            "Invalid input",
            "Unrecognized command",
            "^",
            "Unknown command",
        ]
        return any(keyword in output for keyword in invalid_patterns)

    def disconnect(self) -> None:
        self.logger.info("Closing SSH resources...")

        try:
            if hasattr(self, "shell") and self.shell:
                self.shell.close()
                self.logger.info("Interactive shell closed.")
        except Exception as e:
            self.logger.warning(f"Faile to close shell: {e}")
        finally:
            self.shell = None

        try:
            if hasattr(self, "client") and self.client:
                self.client.close()
                self.logger.info("Target host connection closed.")
        except Exception as e:
            self.logger.warning(f"Failed to close target host connection: {e}")
        finally:
            self.client = None

        try:
            if hasattr(self, "jump_client") and self.jump_client:
                self.jump_client.close()
                self.logger.info("Jump host connection closed.")
        except Exception as e:
            self.logger.warning(f"Failed to close jump host connection: {e}")
        finally:
            self.jump_client = None

        self.logger.info("All SSH resources have been released.")