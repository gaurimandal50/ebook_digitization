#!/usr/bin/env python3
import json
import os
import sys
import re

current_full_path = '' #works with relative path

def verify_page_name_pattern(page:str) -> bool:
    #if(bool(re.match('[a-z]{1,}_[0-9]{1,}[.][a-z]{1,}', page)) == False):
    if(bool(re.match('.*?[_][0-9]{1,}[.][a-z]{1,}', page)) == False):
        return False
    return True

#in verify_name_format Only single space, single underscore and single apostrophe
#is allowed and no other special characters allowed.
def verify_name_format(name:str) -> bool:
    #checking for double spaces
    if "  " in name:
        print("Double spaces found in name " + name)
        return False

    #checking for double underscores
    if "__" in name:
        print("Double underscores found in name " + name)
        return False

    #checking for double apostrophes
    if "\'\'" in name:
        print("Double apostrophe found in name " + name)
        return False

    #checking for other special characters
    if(bool(re.match('^[a-zA-Z0-9\'_ .]*$', name))==False):
        print("Special characters other than space, underscore and apostrophe found")
        return False

    return True

#get_curr_dir_name returns last directory name of a path.
#e.g. in A/B/C/D it returns D
def get_curr_dir_name(path:str):
    curr_directory_name = path.split('/')[-1]
    return curr_directory_name

#format_path_name basically creates page name from full absolute path by replacing all the '/' with '_'
def format_path_name(path:str):
    lst = path.split('/')
    formatted_string = ''
    for word in lst:
            formatted_string=formatted_string + word + '_'

    formatted_string = formatted_string[0:-1]
    return formatted_string

#get_smallest_file_name_index finds the least index among all the file names provided in dir_list,
#e.g. if files are image_1.jpg, image_2.pdf, image_5.jpg then 1 will be the smallest index and it is
#returned from function.
#returns 0 when error occurs
def get_smallest_file_name_index(dir_list:list, current_path: str) -> int:
    least_index = 0
    for page in dir_list:
        old_path=current_path + '/' + page
        if os.path.isfile(old_path):  #Processing only files and not directories
            """image_1.jpg"""
            if verify_name_format(page) is False:
                continue
            if verify_page_name_pattern(page) is False:
                continue

            basenames=page.split('.')
            name_segments=basenames[-2].split('_')
            name_index=int(name_segments[-1])
            if least_index == 0:
                least_index = name_index
            elif least_index > name_index:
                least_index = name_index
    return least_index
    

def process_dict(data:dict) -> int:
    global current_full_path
    org_full_path = current_full_path
    if "Title" in data:
        directory_name = data["Title"]
        if current_full_path == '':
            current_full_path = directory_name
        else:
            current_full_path = current_full_path + '/' + get_curr_dir_name(current_full_path) + '_' + directory_name
        directory_name = ''
        dir_list = os.listdir(current_full_path)
        least_index = get_smallest_file_name_index(dir_list, current_full_path)
        for page in dir_list:
                old_path=current_full_path + '/' + page
                if os.path.isfile(old_path): #Processing only files and not directories
                    if verify_name_format(page) is False:
                        print("Error: page name " + page + " is not valid. Skipping")
                        print("Name must not have more than one underscores or spaces or apostrophes in one place.")
                        print("Name must not have any other special characters other than space, underscore and apostrophe")
                        continue
                    if verify_page_name_pattern(page) is False:
                        print("Invalid page name format of file " + page + ". Valid format is *?[_][0-9]{1,}[.][a-z]{1,} e.g. this_image_101.pdf")
                        print("Skipping this file")
                        continue

                    basenames=page.split('.')
                    extension=basenames[-1]
                    name_segments=basenames[-2].split('_')
                    name_index=int(name_segments[-1])
                    formatted_path_name = get_curr_dir_name(current_full_path)
                    formatted_page_name = formatted_path_name+'_page '+ str(name_index - least_index + 1) + '.' + extension #creates page name with index and ext
                    new_path=current_full_path+'/'+ formatted_page_name #Creates full relative path
                    print('['+ old_path + ']'+ " ====>  " +'['+ new_path +"]\n")
                    os.rename(old_path, new_path)
            

    if "Topics" in data:
        Topics = data["Topics"]
        if Topics is not None:
            for Topic_dict in Topics:
                process_dict(Topic_dict) #Calling recursively
    current_full_path = org_full_path


#TODO: Implement for multiple files
arglen = len(sys.argv)
if(arglen != 2):
    print("Please pass json format filename in command line argument")
    exit(-1)

filename = sys.argv[1]
print("Processing file: ", filename)
try:
    # Opening JSON file
    jfile = open(filename)

    # returns JSON object as
    # a dictionary
    data = json.load(jfile)
    # Closing file
    jfile.close()
except(KeyError, json.decoder.JSONDecodeError) as e:
    print("Error: " + str(e))
    exit(-1)

#print(data)
process_dict(data)
