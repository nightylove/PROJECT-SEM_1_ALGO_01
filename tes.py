file = open('data.txt', 'w')
file.write('Rahmadi subagio kasep pisan anyingggg,,,budak sha anyinggg jelema etaaaaaaaaa,ketua bansel\n')
file.close()


file = open('data.txt', 'r')
print(file.read())
file.close()

with open('data.txt','r') as f:
    for baris in f:
        print(baris.strip())

with open('data.txt','a') as f:
    f.write('budak bager jeng pang solehna saduanya\n')

with open('data.txt','r') as f:
    print(f.read())