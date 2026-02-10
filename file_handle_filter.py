input_file="/var/log/dpkg.log"
output_file="install.txt"

try:
    with open(input_file,"r") as src, open(output_file,"w") as dest:
        found_count=0
        for lines in src:
            if "install" in lines:
                dest.write(lines)
                found_count+=1
        print(f"Success!! Found {found_count} installed packages")
        print(f"List saved to {output_file}")
except FileNotFoundError:
    print("Sorry thye provided file does not exist")
except PermissionError:
    print("The file does not have the necessary permissions")