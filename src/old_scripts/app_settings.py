# '''
# keeps instances of settings so that they are mutable as program progesses
# '''
# from src.config.config_settings import ConfigSettings
# from src.config.user_settings import UserSettings 


# from pydantic_settings import BaseSettings, SettingsConfigDict
# # FIXME: removed from use 

# # [x]: binds config and user settigns 
# class AppSettings: 
#     '''
#     unifies the config and user settings 
#     also allows for the config and user settings to be updated as neeeded 

#     to update, use: settings.user.model_copy(update=...) 

#     note keep this class as regular class, and not basesettings 
#         this will prevent mode_copy update issues from api from frozen vs unfrozen basesettings 
#     '''
#     def __init__(self) -> None:
#         self.config_settings= ConfigSettings()
#         self.user_settings = UserSettings()


#     def update_user_settings(self, new_values: dict) -> None : 
#         ''' reassign with new instance, useful for frozen basesettings'''
#         self.user_settings = self.user_settings.model_copy(update = new_values) # new copy


# app_settings= AppSettings()

