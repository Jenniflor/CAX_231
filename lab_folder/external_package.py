# Requires colorama; install with: pip install colorama
import colorama
colorama.init(autoreset=True)#resets color back to default after each print statement

print(colorama.Fore.GREEN + "Adding Color to Your Python Output")
print(colorama.Fore.RED + "This second text is a different color.")
print("And this text returns back to default color because of the autoreset feature.")
print("Isn't it great?"+ colorama.Fore.BLUE +"YES!")