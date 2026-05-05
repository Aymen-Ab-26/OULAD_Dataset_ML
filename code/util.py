SUBFILES_DIRECTORY = "data/studentVle_subfiles/"

# Created to be able to push the dataset to github, only executed once.
# The original file (studentVle.csv) has been deleted
# due to its large size that prevented us from pushing the changes to the repository
def divide_to_subfiles(numberOfLinesPerFile: int = 1_000_000):
    try:
        with open("data/studentVle.csv","r") as src:
            features = src.readline()
            num_line = 0
            subfile_id  = 1
            subfile = open(f"{SUBFILES_DIRECTORY}studentVle{subfile_id}.csv","w")
            subfile.write(features)
            while (line := src.readline()) != "":
                num_line += 1
                if num_line == numberOfLinesPerFile:
                    num_line = 1
                    subfile.close() # close finished subfile file
                    subfile_id += 1
                    subfile = open(f"{SUBFILES_DIRECTORY}studentVle{subfile_id}.csv","w") # create a new sub file
                    #subfile.write(features) # write features first (like the original one)
                subfile.write(line)
            subfile.close()
    except FileNotFoundError:
        print("The file studentVle.csv does not exist (anymore). This function has already been executed.")

# For debug purposes
def delete_subfiles():
    import shutil
    shutil.rmtree("{SUBFILES_DIRECTORY}")

# Used to reconstruct the data of the subfiles created from the
# large file (studentVle.csv) that could not be pushed to the repository.
# Returns the total lines as if it was read from the original file (studentVle.csv).
def reconstruct_large_file() -> str:
    from pathlib import Path
    subfiles_paths = [str(f) for f in Path(SUBFILES_DIRECTORY).iterdir() if f.is_file()]
    print(subfiles_paths)
    output = ""
    for path in subfiles_paths:
        with open(path,"r") as subfile:
            #output += "".join(subfile.readlines()[1 if name.find("1") != -1 else 0:])
            output += "".join(subfile.readlines())
    return output