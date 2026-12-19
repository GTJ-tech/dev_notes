"""Print, input, len() and type conversion, plus terminal tips."""

#python to access shell , ctrl Z to leave something
#cls to clear terminal
#py or python to run a file
#cd .. return to main folder , cd foldernane to navigate to it
#ctrl z to leave something the terminal
#Press Ctrl + Shift + P Type Toggle Overtype Mode and press Enter#
#clear to clear the cmd line

print('hello world')
print('what is your name?')
myName = input()
print('It is good to meet you, ' + myName)
print('The length of your name is:')
print(len(myName))
print('what is your age?')
myAge = input()
print('You will be ' + str(int(myAge) + 1 ) + ' in a year.')
