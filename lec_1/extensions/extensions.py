# User input
filename = input("File name: ").lower().strip()

#split on basis of .ext
ext = filename.split(sep='.')
var = ext[-1]
#print(var)
#match .ext with our data and give output
match var:
    case 'gif':
        print("image/gif")
    case 'jpg' | 'jpeg':
        print("image/jpeg")
    case 'png':
        print("image/png")
    case 'pdf':
        print("application/pdf")
    case 'txt':
        print("text/plain")
    case 'zip':
        print("application/zip")
    case _ :
        print("application/octet-stream")
        
