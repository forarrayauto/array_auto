from types import FunctionType
from abc import ABC, abstractmethod
from infrastructure.utils.assertions import Assertion
from infrastructure.utils.ssh_helpers import Ssh
from infrastructure.utils.decorators import Decorator
from infrastructure.utils.apv_helpers import Apv
from infrastructure.utils.remote_http import RemoteHttpServerManager
from infrastructure.utils.logger import logger_instance


class AbstractTestBase(ABC):

    @abstractmethod
    def setup(self) -> None:
        pass

    @abstractmethod
    def teardown(self) -> None:
        pass

    def setup_method(self, method: FunctionType) -> None:
        self._method_name = method.__name__
        self.logger = logger_instance.get_logger_adapter(
            self.__class__.__name__, self._method_name
        )
        self.assertion = Assertion(logger=self.logger)
        self.ssh = Ssh(logger=self.logger)
        self.decorator = Decorator()
        self.apv = Apv(logger=self.logger, ssh=self.ssh)
        self.http_server_manager = RemoteHttpServerManager(
            logger=self.logger, ssh=self.ssh
        )
        self.setup()

    def teardown_method(self, method: FunctionType) -> None:
        self.teardown()
