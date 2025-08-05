import logging
import pytest
from typing import Optional, Union
from infrastructure.utils.ssh_helpers import Ssh


class RemoteHttpServerManager:
    HTTP_SERVER_COMMAND = "python3 -m http.server"

    def __init__(
        self,
        logger: Optional[Union[logging.Logger, logging.LoggerAdapter]] = None,
        ssh: Optional[Ssh] = None,
    ):
        self.logger = logger or logging.getLogger(__name__)
        self.ssh = ssh or Ssh(logger=self.logger)

    def close_http_server(
        self,
        server_port: int = 8000,
    ) -> bool:
        try:
            self.logger.info(
                f"Attempting to close any existing HTTP server on port {server_port}..."
            )
            self.ssh.send_command_in_shell(
                f'pkill -f "{self.HTTP_SERVER_COMMAND} {server_port}"'
            )
            return True
    
        except Exception as e:
            self.logger.error(f"Failed to close HTTP server: {e}")
            return False

    def prepare_http_server(
        self,
        server_name: str,
        server_port: int = 8000,
        log_path: str = "/tmp/http_server.log",
    ) -> bool:
        try:
            self.logger.info(
                f"Preparing HTTP server for '{server_name}' on port {server_port}..."
            )

            self.logger.info("Creating index.html with server identity...")
            self.ssh.send_command_in_shell(
                f'echo "Hello from {server_name}" > ~/index.html'
            )

            self.close_http_server(server_port=8000)

            self.logger.info(
                f"Clearing existing HTTP server log at: {log_path} ..."
            )
            self.ssh.send_command_in_shell(f'echo "" > {log_path}')

            self.logger.info("Launching new HTTP server in background...")
            launch_cmd = (
                f"nohup {self.HTTP_SERVER_COMMAND} {server_port} "
                f"--directory ~ > {log_path} 2>&1 &"
            )
            self.ssh.send_command_in_shell(launch_cmd)

            self.logger.info(
                f"HTTP server started successfully on port {server_port}. Logs at: {log_path}"
            )
            self.logger.info(
                "Remote HTTP server environment prepared successfully."
            )
            return True

        except Exception as e:
            self.logger.error(f"Failed to prepare HTTP server: {e}")
            return False
            

    def get_server_log(
        self,
        server_name: str,
        lines: int = 10,
        log_path: str = "/tmp/http_server.log",
    ) -> None:
        log = self.ssh.send_command_in_shell(f"tail -n {lines} {log_path}")
        self.logger.info(f"{server_name}'s log:\n{log}")
