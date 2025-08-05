from dataclasses import dataclass
import os


@dataclass(frozen=True)
class MetaConfig:
    test_executor: str

    @classmethod
    def load_config(cls) -> "MetaConfig":
        test_executor = "Array SQA "
        return cls(test_executor)


@dataclass(frozen=True)
class ServerConfig:

    name: str
    host: str
    username: str
    password: str
    port: 22


@dataclass(frozen=True)
class JumpServerConfig:

    server: ServerConfig

    @classmethod
    def load_config(cls) -> "JumpServerConfig":

        def load_server(prefix: str) -> "ServerConfig":
            return ServerConfig(
                name=os.getenv(f"{prefix}_NAME", "GD"),
                host=os.getenv(f"{prefix}_HOST", "192.168.10.73"),
                username=os.getenv(f"{prefix}_USERNAME", "auto100"),
                password=os.getenv(f"{prefix}_PASSWORD", "11111111"),
                port=int(os.getenv(f"{prefix}_PORT", "22")),
            )

        return cls(server=load_server("JUMP_SERVER"))


@dataclass(frozen=True)
class APVServerConfig:

    server: ServerConfig

    @classmethod
    def load_config(cls) -> "APVServerConfig":

        def load_server(prefix: str) -> "ServerConfig":
            return ServerConfig(
                name=os.getenv(f"{prefix}_NAME", "APV"),
                host=os.getenv(f"{prefix}_HOST", "192.168.56.51"),
                username=os.getenv(f"{prefix}_USERNAME", "array"),
                password=os.getenv(f"{prefix}_PASSWORD", "admin"),
                port=int(os.getenv(f"{prefix}_PORT", "22")),
            )

        return cls(server=load_server("APV"))


@dataclass(frozen=True)
class ServerOneConfig:

    server: ServerConfig

    @classmethod
    def load_config(cls) -> "ServerOneConfig":

        def load_server(prefix: str) -> "ServerConfig":
            return ServerConfig(
                name=os.getenv(f"{prefix}_NAME", "server1"),
                host=os.getenv(f"{prefix}_HOST", "192.168.56.11"),
                username=os.getenv(f"{prefix}_USERNAME", "server1"),
                password=os.getenv(f"{prefix}_PASSWORD", "11111111"),
                port=int(os.getenv(f"{prefix}_PORT", "22")),
            )

        return cls(server=load_server("SERVER1"))


@dataclass(frozen=True)
class ServerTwoConfig:

    server: ServerConfig

    @classmethod
    def load_config(cls) -> "ServerTwoConfig":

        def load_server(prefix: str) -> "ServerConfig":
            return ServerConfig(
                name=os.getenv(f"{prefix}_NAME", "server2"),
                host=os.getenv(f"{prefix}_HOST", "192.168.56.12"),
                username=os.getenv(f"{prefix}_USERNAME", "server2"),
                password=os.getenv(f"{prefix}_PASSWORD", "11111111"),
                port=int(os.getenv(f"{prefix}_PORT", "22")),
            )

        return cls(server=load_server("SERVER2"))


@dataclass(frozen=True)
class ClientOneConfig:

    server: ServerConfig

    @classmethod
    def load_config(cls) -> "ClientOneConfig":

        def load_server(prefix: str) -> "ServerConfig":
            return ServerConfig(
                name=os.getenv(f"{prefix}_NAME", "client1"),
                host=os.getenv(f"{prefix}_HOST", "192.168.56.21"),
                username=os.getenv(f"{prefix}_USERNAME", "client1"),
                password=os.getenv(f"{prefix}_PASSWORD", "11111111"),
                port=int(os.getenv(f"{prefix}_PORT", "22")),
            )

        return cls(server=load_server("CLIENT1"))


META_CONFIG = MetaConfig.load_config()
JUMP_SERVER_CONFIG = JumpServerConfig.load_config()
APV_SERVER_CONFIG = APVServerConfig.load_config()
SERVER_ONE_CONFIG = ServerOneConfig.load_config()
SERVER_TWO_CONFIG = ServerTwoConfig.load_config()
CLIENT_ONE_CONFIG = ClientOneConfig.load_config()
