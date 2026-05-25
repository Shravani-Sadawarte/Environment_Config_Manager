from config import Config

Config.validate()

print("Application Started")
print("Project Name:", Config.APP_NAME)
print("Port:", Config.PORT)
