import os


# if(not os.path.exists("data")):
#     os.mkdir("data/programs")


if(not os.path.exists("data2")):
    os.mkdir("data2/programs2")
# for i in range(1,101):
  #  os.mkdir(f"data/programs/day{i}")
    # os.rename(f"data/programs/day{i}", f"data/programs/tutorial{i}")
    # os.rename(f"data/programs/tutorial{i}", f"data/programs/tutorial {i}")

# if(not os.path.exists)
# os.mkdir("data2/programs2/my1")
# os.mkdir("data2/programs2/my2")
# os.mkdir("data2/programs2/my3")

folder2=os.listdir("data2/programs2")
print(folder2)

folders=os.listdir("data/programs")
# print(folders)

print(os.getcwd())

# os.rmdir("data")