from typing import Union


def flatten_array(files: list[Union[str, list[str]]]) -> list[str]:
    output: list[str] = []
    for item in files:
        if isinstance(item, list):
            output.extend(item)
        else:
            output.append(item)
    return output


# Input:  ["file_0", "file_1", "file_2", ["file_3", "file_4"]]
# Output: ["file_0", "file_1", "file_2", "file_3", "file_4"]


def flatten_array_v2(files: list[Union[str, list[str]]]) -> list[str]:
    return [
        item
        for sublist in (f if isinstance(f, list) else [f] for f in files)
        for item in sublist
    ]


Input = [1, [2, 3], [4, [5, 6]]]
# Output: [1, 2, 3, 4, 5, 6]


def deepflattern(arr: list) -> list:
    result = []
    
    for item in arr:
        if isinstance(item, list):
            result.extend(deepflattern(item))
        else:
            result.append(item)
    return result
            
print(deepflattern(Input))


# Day 1 — Flatten Nested Array
Input = ["file_0", "file_1", ["file_2", "file_3"]]
# Output: ["file_0", "file_1", "file_2", "file_3"]
# Rule:   No AI. No Google. Just you.

def flatten_array(files: list) -> list[str]:
    output = []
    
    for file in files:
        if isinstance(file, list):
            output.extend(file)
        else:
            output.append(file)
    return output

print(flatten_array(Input))