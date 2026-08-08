
# TypedDict


# from typing import TypedDict

# class Movie(TypedDict):
#     name: str
#     year: int
    
# movie=Movie(name="Inception", year='2010')
# print(movie)

#===============================

#union


# from typing import Union
# def square(x:Union[int,float])->float:
#     return x*x


# print(square(5))  # Output: 25



#==============================

#Optional

# from typing import Optional

# def nice_message(name:Optional[str])->None:
#     if name is None:
#         print('Hey random person')
#     else:
#         print(f'Hey {name}')
# nice_message(34) # Output: Hey John



#============

#Any

# from typing import Any

# def varsha(x:any)->None:
#     print(x)
# varsha('infirnity') # Output: Hello



#========================

#Lambda Functions
number=[1,2,3]


sq_list=list(map(lambda x:x*x,number))
print(sq_list)


