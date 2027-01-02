#!/usr/bin/python3
def element_at(my_list, idx):
    if idx > len(my_list) - 1 or idx < 0:
        print("{}".format("None"))
    else:
        print("Element at index {:d} is {}".format(idx, my_list[idx]))
element_at()
