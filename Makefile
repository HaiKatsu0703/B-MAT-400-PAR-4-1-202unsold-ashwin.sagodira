##
## EPITECH PROJECT, 2022
## delivery [WSL: Ubuntu]
## File description:
## Makefile
##

SRC	=	src/202unsold.py

OBJ	=	$(SRC)

NAME =	202unsold

all:
	cp --o $(OBJ) $(NAME)

clean:
	rm $(NAME)
	rm -f *.o
	rm -f *.c~
	rm -f *.~
	rm -f *.h~
	rm -f *.gcno
	rm -f *.gcda

fclean: clean

re: fclean