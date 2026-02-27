"""Naiwniak, autor: Al Sweigart."""

print('Naiwniak, autor: Al Sweigart.')

while True:     # Główana pętla programu.
    print('Chcesz znaleźć zajęcie na wiele godzin dla osoby łatwowiernej? T/N')
    response = input('> ')  # Pobierz odpowiedź gracza.
    if response.lower() == 'nie' or response.lower() == 'n':
        break   # Jeśli 'nie', wyjdź z pętli.
    if response.lower() == 'tak' or response.lower() == 't':
        continue # Jeśli 'tak', wykonuj dalej tę pętle, wracając do poczatku.
    print(f"{response} nie jest odpowiedzią typu tak/nie.")

print('Dziękujemy. Życzymy miłego dnia!')