from recess.proto.defs.play.games.battlestar.client.v1.proto import notification_settings_pb2 as _notification_settings_pb2
from recess.proto.defs.play.games.battlestar.shared.v1.proto import dynasty_metadata_pb2 as _dynasty_metadata_pb2
from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2 as _shared_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LicenseComponent(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNSPECIFIED_LICENSE_COMPONENT: _ClassVar[LicenseComponent]
    LICENSE_FOLDER: _ClassVar[LicenseComponent]
    LICENSE_GOOGLE_DESKTOP_SERVICES_HOST: _ClassVar[LicenseComponent]
    LICENSE_GOOGLE_PLAY_STORE: _ClassVar[LicenseComponent]
    LICENSE_GOOGLE_PLAY_GAMES: _ClassVar[LicenseComponent]
    LICENSE_GOOGLE_PLAY_SERVICES: _ClassVar[LicenseComponent]

class BuiltInPage(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNSPECIFIED_BUILT_IN_PAGE: _ClassVar[BuiltInPage]
    LICENSES_PAGE: _ClassVar[BuiltInPage]
    ERROR_CONNECTED_PAGE: _ClassVar[BuiltInPage]
    ERROR_DISCONNECTED_PAGE: _ClassVar[BuiltInPage]
    ERROR_CODE_PAGE: _ClassVar[BuiltInPage]

class Platform(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PLATFORM_UNKNOWN: _ClassVar[Platform]
    PLATFORM_ANDROID: _ClassVar[Platform]
    PLATFORM_PC: _ClassVar[Platform]
UNSPECIFIED_LICENSE_COMPONENT: LicenseComponent
LICENSE_FOLDER: LicenseComponent
LICENSE_GOOGLE_DESKTOP_SERVICES_HOST: LicenseComponent
LICENSE_GOOGLE_PLAY_STORE: LicenseComponent
LICENSE_GOOGLE_PLAY_GAMES: LicenseComponent
LICENSE_GOOGLE_PLAY_SERVICES: LicenseComponent
UNSPECIFIED_BUILT_IN_PAGE: BuiltInPage
LICENSES_PAGE: BuiltInPage
ERROR_CONNECTED_PAGE: BuiltInPage
ERROR_DISCONNECTED_PAGE: BuiltInPage
ERROR_CODE_PAGE: BuiltInPage
PLATFORM_UNKNOWN: Platform
PLATFORM_ANDROID: Platform
PLATFORM_PC: Platform

class DesktopRequest(_message.Message):
    __slots__ = ("install_game_request", "cancel_install_request", "update_game_request", "uninstall_game_request", "launch_game_request", "login_request", "logout_request", "change_user_settings_request", "accept_tos_request", "complete_onboarding_request", "restart_client_request", "show_dev_tools_request", "show_component_license_request", "show_built_in_page_request", "launch_feedback_request", "launch_advanced_settings_request", "user_interaction_request", "confirm_account_switch_request", "reset_purchase_auth_settings_request", "reset_ad_id_request", "configure_hypervisor_request", "launch_settings_request", "show_about_box_request", "snapshot_memory_request", "create_shortcuts_request", "set_continuation_deep_link_request", "change_notification_settings_request", "refresh_windows_notification_setting_request", "switch_instance_request", "update_profile_info_request", "launch_purchase_request", "get_install_location_info_request", "prepare_purchase_request", "start_emulator_install_request", "pause_install_request", "resume_install_request")
    INSTALL_GAME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CANCEL_INSTALL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_GAME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UNINSTALL_GAME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_GAME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    LOGIN_REQUEST_FIELD_NUMBER: _ClassVar[int]
    LOGOUT_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CHANGE_USER_SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    ACCEPT_TOS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    COMPLETE_ONBOARDING_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESTART_CLIENT_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SHOW_DEV_TOOLS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SHOW_COMPONENT_LICENSE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SHOW_BUILT_IN_PAGE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_FEEDBACK_REQUEST_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_ADVANCED_SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    USER_INTERACTION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CONFIRM_ACCOUNT_SWITCH_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESET_PURCHASE_AUTH_SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESET_AD_ID_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CONFIGURE_HYPERVISOR_REQUEST_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SHOW_ABOUT_BOX_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SNAPSHOT_MEMORY_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CREATE_SHORTCUTS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_CONTINUATION_DEEP_LINK_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CHANGE_NOTIFICATION_SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    REFRESH_WINDOWS_NOTIFICATION_SETTING_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SWITCH_INSTANCE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_PROFILE_INFO_REQUEST_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_PURCHASE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    GET_INSTALL_LOCATION_INFO_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PREPARE_PURCHASE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    START_EMULATOR_INSTALL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PAUSE_INSTALL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESUME_INSTALL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    install_game_request: InstallGameRequest
    cancel_install_request: CancelInstallRequest
    update_game_request: UpdateGameRequest
    uninstall_game_request: UninstallGameRequest
    launch_game_request: LaunchGameRequest
    login_request: LoginRequest
    logout_request: LogoutRequest
    change_user_settings_request: _shared_pb2.ChangeUserSettingsRequest
    accept_tos_request: AcceptTosRequest
    complete_onboarding_request: CompleteOnboardingRequest
    restart_client_request: RestartClientRequest
    show_dev_tools_request: ShowDevToolsRequest
    show_component_license_request: ShowComponentLicenseRequest
    show_built_in_page_request: ShowBuiltInPageRequest
    launch_feedback_request: LaunchFeedbackRequest
    launch_advanced_settings_request: LaunchAdvancedSettingsRequest
    user_interaction_request: UserInteractionRequest
    confirm_account_switch_request: ConfirmAccountSwitchRequest
    reset_purchase_auth_settings_request: ResetPurchaseAuthSettingsRequest
    reset_ad_id_request: ResetAdIdRequest
    configure_hypervisor_request: ConfigureHypervisorRequest
    launch_settings_request: LaunchSettingsRequest
    show_about_box_request: ShowAboutBoxRequest
    snapshot_memory_request: SnapshotMemoryRequest
    create_shortcuts_request: CreateShortcutsRequest
    set_continuation_deep_link_request: SetContinuationDeepLinkRequest
    change_notification_settings_request: ChangeNotificationSettingsRequest
    refresh_windows_notification_setting_request: RefreshWindowsNotificationSettingRequest
    switch_instance_request: SwitchInstanceRequest
    update_profile_info_request: UpdateProfileInfoRequest
    launch_purchase_request: LaunchPurchaseRequest
    get_install_location_info_request: GetInstallLocationInfoRequest
    prepare_purchase_request: PreparePurchaseRequest
    start_emulator_install_request: StartEmulatorInstallRequest
    pause_install_request: PauseInstallRequest
    resume_install_request: ResumeInstallRequest
    def __init__(self, install_game_request: _Optional[_Union[InstallGameRequest, _Mapping]] = ..., cancel_install_request: _Optional[_Union[CancelInstallRequest, _Mapping]] = ..., update_game_request: _Optional[_Union[UpdateGameRequest, _Mapping]] = ..., uninstall_game_request: _Optional[_Union[UninstallGameRequest, _Mapping]] = ..., launch_game_request: _Optional[_Union[LaunchGameRequest, _Mapping]] = ..., login_request: _Optional[_Union[LoginRequest, _Mapping]] = ..., logout_request: _Optional[_Union[LogoutRequest, _Mapping]] = ..., change_user_settings_request: _Optional[_Union[_shared_pb2.ChangeUserSettingsRequest, _Mapping]] = ..., accept_tos_request: _Optional[_Union[AcceptTosRequest, _Mapping]] = ..., complete_onboarding_request: _Optional[_Union[CompleteOnboardingRequest, _Mapping]] = ..., restart_client_request: _Optional[_Union[RestartClientRequest, _Mapping]] = ..., show_dev_tools_request: _Optional[_Union[ShowDevToolsRequest, _Mapping]] = ..., show_component_license_request: _Optional[_Union[ShowComponentLicenseRequest, _Mapping]] = ..., show_built_in_page_request: _Optional[_Union[ShowBuiltInPageRequest, _Mapping]] = ..., launch_feedback_request: _Optional[_Union[LaunchFeedbackRequest, _Mapping]] = ..., launch_advanced_settings_request: _Optional[_Union[LaunchAdvancedSettingsRequest, _Mapping]] = ..., user_interaction_request: _Optional[_Union[UserInteractionRequest, _Mapping]] = ..., confirm_account_switch_request: _Optional[_Union[ConfirmAccountSwitchRequest, _Mapping]] = ..., reset_purchase_auth_settings_request: _Optional[_Union[ResetPurchaseAuthSettingsRequest, _Mapping]] = ..., reset_ad_id_request: _Optional[_Union[ResetAdIdRequest, _Mapping]] = ..., configure_hypervisor_request: _Optional[_Union[ConfigureHypervisorRequest, _Mapping]] = ..., launch_settings_request: _Optional[_Union[LaunchSettingsRequest, _Mapping]] = ..., show_about_box_request: _Optional[_Union[ShowAboutBoxRequest, _Mapping]] = ..., snapshot_memory_request: _Optional[_Union[SnapshotMemoryRequest, _Mapping]] = ..., create_shortcuts_request: _Optional[_Union[CreateShortcutsRequest, _Mapping]] = ..., set_continuation_deep_link_request: _Optional[_Union[SetContinuationDeepLinkRequest, _Mapping]] = ..., change_notification_settings_request: _Optional[_Union[ChangeNotificationSettingsRequest, _Mapping]] = ..., refresh_windows_notification_setting_request: _Optional[_Union[RefreshWindowsNotificationSettingRequest, _Mapping]] = ..., switch_instance_request: _Optional[_Union[SwitchInstanceRequest, _Mapping]] = ..., update_profile_info_request: _Optional[_Union[UpdateProfileInfoRequest, _Mapping]] = ..., launch_purchase_request: _Optional[_Union[LaunchPurchaseRequest, _Mapping]] = ..., get_install_location_info_request: _Optional[_Union[GetInstallLocationInfoRequest, _Mapping]] = ..., prepare_purchase_request: _Optional[_Union[PreparePurchaseRequest, _Mapping]] = ..., start_emulator_install_request: _Optional[_Union[StartEmulatorInstallRequest, _Mapping]] = ..., pause_install_request: _Optional[_Union[PauseInstallRequest, _Mapping]] = ..., resume_install_request: _Optional[_Union[ResumeInstallRequest, _Mapping]] = ...) -> None: ...

class LaunchGameRequest(_message.Message):
    __slots__ = ("package_name", "platform")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    platform: Platform
    def __init__(self, package_name: _Optional[str] = ..., platform: _Optional[_Union[Platform, str]] = ...) -> None: ...

class InstallGameRequest(_message.Message):
    __slots__ = ("package_name", "attempt_free_purchase", "acquisition_token", "download_url", "platform", "game_install_referrer", "dynasty_metadata", "continuation_reason", "install_volume_id", "wpk_version_code", "wpk_version_name", "package_type")
    class PackageType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PACKAGE_TYPE_UNKNOWN: _ClassVar[InstallGameRequest.PackageType]
        PACKAGE_TYPE_ANDROID: _ClassVar[InstallGameRequest.PackageType]
        PACKAGE_TYPE_PC_LEGACY: _ClassVar[InstallGameRequest.PackageType]
        PACKAGE_TYPE_PC_DMI: _ClassVar[InstallGameRequest.PackageType]
        PACKAGE_TYPE_PC_PMI: _ClassVar[InstallGameRequest.PackageType]
    PACKAGE_TYPE_UNKNOWN: InstallGameRequest.PackageType
    PACKAGE_TYPE_ANDROID: InstallGameRequest.PackageType
    PACKAGE_TYPE_PC_LEGACY: InstallGameRequest.PackageType
    PACKAGE_TYPE_PC_DMI: InstallGameRequest.PackageType
    PACKAGE_TYPE_PC_PMI: InstallGameRequest.PackageType
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    ATTEMPT_FREE_PURCHASE_FIELD_NUMBER: _ClassVar[int]
    ACQUISITION_TOKEN_FIELD_NUMBER: _ClassVar[int]
    DOWNLOAD_URL_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    GAME_INSTALL_REFERRER_FIELD_NUMBER: _ClassVar[int]
    DYNASTY_METADATA_FIELD_NUMBER: _ClassVar[int]
    CONTINUATION_REASON_FIELD_NUMBER: _ClassVar[int]
    INSTALL_VOLUME_ID_FIELD_NUMBER: _ClassVar[int]
    WPK_VERSION_CODE_FIELD_NUMBER: _ClassVar[int]
    WPK_VERSION_NAME_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    attempt_free_purchase: bool
    acquisition_token: str
    download_url: str
    platform: Platform
    game_install_referrer: str
    dynasty_metadata: _dynasty_metadata_pb2.DynastyMetadata
    continuation_reason: str
    install_volume_id: str
    wpk_version_code: int
    wpk_version_name: str
    package_type: InstallGameRequest.PackageType
    def __init__(self, package_name: _Optional[str] = ..., attempt_free_purchase: _Optional[bool] = ..., acquisition_token: _Optional[str] = ..., download_url: _Optional[str] = ..., platform: _Optional[_Union[Platform, str]] = ..., game_install_referrer: _Optional[str] = ..., dynasty_metadata: _Optional[_Union[_dynasty_metadata_pb2.DynastyMetadata, _Mapping]] = ..., continuation_reason: _Optional[str] = ..., install_volume_id: _Optional[str] = ..., wpk_version_code: _Optional[int] = ..., wpk_version_name: _Optional[str] = ..., package_type: _Optional[_Union[InstallGameRequest.PackageType, str]] = ...) -> None: ...

class CancelInstallRequest(_message.Message):
    __slots__ = ("package_name", "platform")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    platform: Platform
    def __init__(self, package_name: _Optional[str] = ..., platform: _Optional[_Union[Platform, str]] = ...) -> None: ...

class PauseInstallRequest(_message.Message):
    __slots__ = ("package_name", "platform")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    platform: Platform
    def __init__(self, package_name: _Optional[str] = ..., platform: _Optional[_Union[Platform, str]] = ...) -> None: ...

class ResumeInstallRequest(_message.Message):
    __slots__ = ("package_name", "platform")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    platform: Platform
    def __init__(self, package_name: _Optional[str] = ..., platform: _Optional[_Union[Platform, str]] = ...) -> None: ...

class UpdateGameRequest(_message.Message):
    __slots__ = ("package_name",)
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    def __init__(self, package_name: _Optional[str] = ...) -> None: ...

class UninstallGameRequest(_message.Message):
    __slots__ = ("package_name", "is_dynasty_game", "platform")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    IS_DYNASTY_GAME_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    is_dynasty_game: bool
    platform: Platform
    def __init__(self, package_name: _Optional[str] = ..., is_dynasty_game: _Optional[bool] = ..., platform: _Optional[_Union[Platform, str]] = ...) -> None: ...

class SwitchInstanceRequest(_message.Message):
    __slots__ = ("instance_id",)
    INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    instance_id: str
    def __init__(self, instance_id: _Optional[str] = ...) -> None: ...

class LogoutRequest(_message.Message):
    __slots__ = ("continue_url",)
    CONTINUE_URL_FIELD_NUMBER: _ClassVar[int]
    continue_url: str
    def __init__(self, continue_url: _Optional[str] = ...) -> None: ...

class LoginRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AcceptTosRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CompleteOnboardingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RestartClientRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ShowDevToolsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ShowComponentLicenseRequest(_message.Message):
    __slots__ = ("license_component",)
    LICENSE_COMPONENT_FIELD_NUMBER: _ClassVar[int]
    license_component: LicenseComponent
    def __init__(self, license_component: _Optional[_Union[LicenseComponent, str]] = ...) -> None: ...

class ShowBuiltInPageRequest(_message.Message):
    __slots__ = ("built_in_page",)
    BUILT_IN_PAGE_FIELD_NUMBER: _ClassVar[int]
    built_in_page: BuiltInPage
    def __init__(self, built_in_page: _Optional[_Union[BuiltInPage, str]] = ...) -> None: ...

class LaunchFeedbackRequest(_message.Message):
    __slots__ = ("post_game_survey_feedback",)
    POST_GAME_SURVEY_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    post_game_survey_feedback: PostGameSurveyFeedback
    def __init__(self, post_game_survey_feedback: _Optional[_Union[PostGameSurveyFeedback, _Mapping]] = ...) -> None: ...

class PostGameSurveyFeedback(_message.Message):
    __slots__ = ("session_id", "package_name")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    package_name: str
    def __init__(self, session_id: _Optional[str] = ..., package_name: _Optional[str] = ...) -> None: ...

class LaunchAdvancedSettingsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UserInteractionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ConfirmAccountSwitchRequest(_message.Message):
    __slots__ = ("confirmed",)
    CONFIRMED_FIELD_NUMBER: _ClassVar[int]
    confirmed: bool
    def __init__(self, confirmed: _Optional[bool] = ...) -> None: ...

class ResetPurchaseAuthSettingsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ResetAdIdRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class LaunchSettingsRequest(_message.Message):
    __slots__ = ("setting",)
    class Setting(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNSPECIFIED_SETTING: _ClassVar[LaunchSettingsRequest.Setting]
        AD_SETTING: _ClassVar[LaunchSettingsRequest.Setting]
        PERMISSIONS_SETTING: _ClassVar[LaunchSettingsRequest.Setting]
        PERMISSIONS_SETTING_MICROPHONE: _ClassVar[LaunchSettingsRequest.Setting]
        GAME_NOTIFICATIONS_SETTING: _ClassVar[LaunchSettingsRequest.Setting]
    UNSPECIFIED_SETTING: LaunchSettingsRequest.Setting
    AD_SETTING: LaunchSettingsRequest.Setting
    PERMISSIONS_SETTING: LaunchSettingsRequest.Setting
    PERMISSIONS_SETTING_MICROPHONE: LaunchSettingsRequest.Setting
    GAME_NOTIFICATIONS_SETTING: LaunchSettingsRequest.Setting
    SETTING_FIELD_NUMBER: _ClassVar[int]
    setting: LaunchSettingsRequest.Setting
    def __init__(self, setting: _Optional[_Union[LaunchSettingsRequest.Setting, str]] = ...) -> None: ...

class ConfigureHypervisorRequest(_message.Message):
    __slots__ = ("details_page_package_name",)
    DETAILS_PAGE_PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    details_page_package_name: str
    def __init__(self, details_page_package_name: _Optional[str] = ...) -> None: ...

class ShowAboutBoxRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SnapshotMemoryRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CreateShortcutsRequest(_message.Message):
    __slots__ = ("package_name", "title", "shortcut_type")
    class ShortcutType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SHORTCUT_TYPE_UNSPECIFIED: _ClassVar[CreateShortcutsRequest.ShortcutType]
        SHORTCUT_TYPE_START_MENU: _ClassVar[CreateShortcutsRequest.ShortcutType]
        SHORTCUT_TYPE_DESKTOP: _ClassVar[CreateShortcutsRequest.ShortcutType]
    SHORTCUT_TYPE_UNSPECIFIED: CreateShortcutsRequest.ShortcutType
    SHORTCUT_TYPE_START_MENU: CreateShortcutsRequest.ShortcutType
    SHORTCUT_TYPE_DESKTOP: CreateShortcutsRequest.ShortcutType
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SHORTCUT_TYPE_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    title: str
    shortcut_type: _containers.RepeatedScalarFieldContainer[CreateShortcutsRequest.ShortcutType]
    def __init__(self, package_name: _Optional[str] = ..., title: _Optional[str] = ..., shortcut_type: _Optional[_Iterable[_Union[CreateShortcutsRequest.ShortcutType, str]]] = ...) -> None: ...

class SetContinuationDeepLinkRequest(_message.Message):
    __slots__ = ("continuation_deep_link",)
    CONTINUATION_DEEP_LINK_FIELD_NUMBER: _ClassVar[int]
    continuation_deep_link: str
    def __init__(self, continuation_deep_link: _Optional[str] = ...) -> None: ...

class ChangeNotificationSettingsRequest(_message.Message):
    __slots__ = ("notification_setting",)
    NOTIFICATION_SETTING_FIELD_NUMBER: _ClassVar[int]
    notification_setting: _containers.RepeatedCompositeFieldContainer[_notification_settings_pb2.NotificationSetting]
    def __init__(self, notification_setting: _Optional[_Iterable[_Union[_notification_settings_pb2.NotificationSetting, _Mapping]]] = ...) -> None: ...

class RefreshWindowsNotificationSettingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateProfileInfoRequest(_message.Message):
    __slots__ = ("instance_id", "gamer_tag", "avatar_image_url")
    INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    GAMER_TAG_FIELD_NUMBER: _ClassVar[int]
    AVATAR_IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    instance_id: str
    gamer_tag: str
    avatar_image_url: str
    def __init__(self, instance_id: _Optional[str] = ..., gamer_tag: _Optional[str] = ..., avatar_image_url: _Optional[str] = ...) -> None: ...

class PointsAcquisitionInformation(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AndroidEmulatorAcquisitionInformation(_message.Message):
    __slots__ = ("android_device_id",)
    ANDROID_DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    android_device_id: str
    def __init__(self, android_device_id: _Optional[str] = ...) -> None: ...

class PreparePurchaseRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class LaunchPurchaseRequest(_message.Message):
    __slots__ = ("item_id", "item_type", "offer_id", "points_acquisition_information", "android_emulator_acquisition_information")
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_TYPE_FIELD_NUMBER: _ClassVar[int]
    OFFER_ID_FIELD_NUMBER: _ClassVar[int]
    POINTS_ACQUISITION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    ANDROID_EMULATOR_ACQUISITION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    item_id: str
    item_type: int
    offer_id: str
    points_acquisition_information: PointsAcquisitionInformation
    android_emulator_acquisition_information: AndroidEmulatorAcquisitionInformation
    def __init__(self, item_id: _Optional[str] = ..., item_type: _Optional[int] = ..., offer_id: _Optional[str] = ..., points_acquisition_information: _Optional[_Union[PointsAcquisitionInformation, _Mapping]] = ..., android_emulator_acquisition_information: _Optional[_Union[AndroidEmulatorAcquisitionInformation, _Mapping]] = ...) -> None: ...

class GetInstallLocationInfoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartEmulatorInstallRequest(_message.Message):
    __slots__ = ("user_requesting_relaunch",)
    USER_REQUESTING_RELAUNCH_FIELD_NUMBER: _ClassVar[int]
    user_requesting_relaunch: bool
    def __init__(self, user_requesting_relaunch: _Optional[bool] = ...) -> None: ...
