from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DynastyMetadata(_message.Message):
    __slots__ = ("installation_details", "uninstallation_details", "launching_details", "wpk_details")
    INSTALLATION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    UNINSTALLATION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    LAUNCHING_DETAILS_FIELD_NUMBER: _ClassVar[int]
    WPK_DETAILS_FIELD_NUMBER: _ClassVar[int]
    installation_details: InstallationDetails
    uninstallation_details: UninstallationDetails
    launching_details: LaunchingDetails
    wpk_details: WpkDetails
    def __init__(self, installation_details: _Optional[_Union[InstallationDetails, _Mapping]] = ..., uninstallation_details: _Optional[_Union[UninstallationDetails, _Mapping]] = ..., launching_details: _Optional[_Union[LaunchingDetails, _Mapping]] = ..., wpk_details: _Optional[_Union[WpkDetails, _Mapping]] = ...) -> None: ...

class InstallationDetails(_message.Message):
    __slots__ = ("download_url", "requires_elevation", "installation_size", "install_registry_location", "emulated_game_also_supported", "accepts_command_line_arguments")
    DOWNLOAD_URL_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_ELEVATION_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_SIZE_FIELD_NUMBER: _ClassVar[int]
    INSTALL_REGISTRY_LOCATION_FIELD_NUMBER: _ClassVar[int]
    EMULATED_GAME_ALSO_SUPPORTED_FIELD_NUMBER: _ClassVar[int]
    ACCEPTS_COMMAND_LINE_ARGUMENTS_FIELD_NUMBER: _ClassVar[int]
    download_url: str
    requires_elevation: bool
    installation_size: InstallationSize
    install_registry_location: RegistryLocation
    emulated_game_also_supported: bool
    accepts_command_line_arguments: bool
    def __init__(self, download_url: _Optional[str] = ..., requires_elevation: _Optional[bool] = ..., installation_size: _Optional[_Union[InstallationSize, _Mapping]] = ..., install_registry_location: _Optional[_Union[RegistryLocation, _Mapping]] = ..., emulated_game_also_supported: _Optional[bool] = ..., accepts_command_line_arguments: _Optional[bool] = ...) -> None: ...

class UninstallationDetails(_message.Message):
    __slots__ = ("uninstall_registry_location", "requires_elevation")
    UNINSTALL_REGISTRY_LOCATION_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_ELEVATION_FIELD_NUMBER: _ClassVar[int]
    uninstall_registry_location: RegistryLocation
    requires_elevation: bool
    def __init__(self, uninstall_registry_location: _Optional[_Union[RegistryLocation, _Mapping]] = ..., requires_elevation: _Optional[bool] = ...) -> None: ...

class LaunchingDetails(_message.Message):
    __slots__ = ("launch_registry_location", "executable_filename", "requires_elevation", "arguments")
    LAUNCH_REGISTRY_LOCATION_FIELD_NUMBER: _ClassVar[int]
    EXECUTABLE_FILENAME_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_ELEVATION_FIELD_NUMBER: _ClassVar[int]
    ARGUMENTS_FIELD_NUMBER: _ClassVar[int]
    launch_registry_location: RegistryLocation
    executable_filename: str
    requires_elevation: bool
    arguments: str
    def __init__(self, launch_registry_location: _Optional[_Union[RegistryLocation, _Mapping]] = ..., executable_filename: _Optional[str] = ..., requires_elevation: _Optional[bool] = ..., arguments: _Optional[str] = ...) -> None: ...

class WpkDetails(_message.Message):
    __slots__ = ("wpk_download_url", "wpk_installer_download_config")
    WPK_DOWNLOAD_URL_FIELD_NUMBER: _ClassVar[int]
    WPK_INSTALLER_DOWNLOAD_CONFIG_FIELD_NUMBER: _ClassVar[int]
    wpk_download_url: str
    wpk_installer_download_config: WpkInstallerDownloadConfig
    def __init__(self, wpk_download_url: _Optional[str] = ..., wpk_installer_download_config: _Optional[_Union[WpkInstallerDownloadConfig, _Mapping]] = ...) -> None: ...

class RegistryLocation(_message.Message):
    __slots__ = ("path", "value_name")
    PATH_FIELD_NUMBER: _ClassVar[int]
    VALUE_NAME_FIELD_NUMBER: _ClassVar[int]
    path: str
    value_name: str
    def __init__(self, path: _Optional[str] = ..., value_name: _Optional[str] = ...) -> None: ...

class InstallationSize(_message.Message):
    __slots__ = ("size_in_bytes",)
    SIZE_IN_BYTES_FIELD_NUMBER: _ClassVar[int]
    size_in_bytes: int
    def __init__(self, size_in_bytes: _Optional[int] = ...) -> None: ...

class WpkInstallerDownloadConfig(_message.Message):
    __slots__ = ("package_name", "version_name", "installation_details", "launch_details", "uninstallation_details")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_NAME_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_DETAILS_FIELD_NUMBER: _ClassVar[int]
    UNINSTALLATION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    version_name: str
    installation_details: WpkInstallationDetails
    launch_details: WpkLaunchDetails
    uninstallation_details: WpkUninstallationDetails
    def __init__(self, package_name: _Optional[str] = ..., version_name: _Optional[str] = ..., installation_details: _Optional[_Union[WpkInstallationDetails, _Mapping]] = ..., launch_details: _Optional[_Union[WpkLaunchDetails, _Mapping]] = ..., uninstallation_details: _Optional[_Union[WpkUninstallationDetails, _Mapping]] = ...) -> None: ...

class WpkInstallationDetails(_message.Message):
    __slots__ = ("installed_path_registry_location", "requires_elevation")
    INSTALLED_PATH_REGISTRY_LOCATION_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_ELEVATION_FIELD_NUMBER: _ClassVar[int]
    installed_path_registry_location: WpkWindowsRegistryLocation
    requires_elevation: bool
    def __init__(self, installed_path_registry_location: _Optional[_Union[WpkWindowsRegistryLocation, _Mapping]] = ..., requires_elevation: _Optional[bool] = ...) -> None: ...

class WpkLaunchDetails(_message.Message):
    __slots__ = ("launch_path_registry_location", "executable_filename", "arguments", "requires_elevation")
    LAUNCH_PATH_REGISTRY_LOCATION_FIELD_NUMBER: _ClassVar[int]
    EXECUTABLE_FILENAME_FIELD_NUMBER: _ClassVar[int]
    ARGUMENTS_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_ELEVATION_FIELD_NUMBER: _ClassVar[int]
    launch_path_registry_location: WpkWindowsRegistryLocation
    executable_filename: str
    arguments: str
    requires_elevation: bool
    def __init__(self, launch_path_registry_location: _Optional[_Union[WpkWindowsRegistryLocation, _Mapping]] = ..., executable_filename: _Optional[str] = ..., arguments: _Optional[str] = ..., requires_elevation: _Optional[bool] = ...) -> None: ...

class WpkUninstallationDetails(_message.Message):
    __slots__ = ("uninstall_string_registry_location", "requires_elevation")
    UNINSTALL_STRING_REGISTRY_LOCATION_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_ELEVATION_FIELD_NUMBER: _ClassVar[int]
    uninstall_string_registry_location: WpkWindowsRegistryLocation
    requires_elevation: bool
    def __init__(self, uninstall_string_registry_location: _Optional[_Union[WpkWindowsRegistryLocation, _Mapping]] = ..., requires_elevation: _Optional[bool] = ...) -> None: ...

class WpkWindowsRegistryLocation(_message.Message):
    __slots__ = ("key", "value_name")
    KEY_FIELD_NUMBER: _ClassVar[int]
    VALUE_NAME_FIELD_NUMBER: _ClassVar[int]
    key: str
    value_name: str
    def __init__(self, key: _Optional[str] = ..., value_name: _Optional[str] = ...) -> None: ...
