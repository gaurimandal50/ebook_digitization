#!/usr/bin/env python3
import json
import os
import sys
import re

current_full_path = ''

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

    #checking for other special characters other than space, underscore and apostrophe.
    #Also checking that there should not be any capital letter in name
    if(bool(re.match('^[a-z0-9\'_ ]*$', name))==False):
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


def process_dict(data:dict) -> int:
    global current_full_path
    org_full_path = current_full_path
    if "Title" in data:
        directory_name = data["Title"]
        if verify_name_format(directory_name) is False:
            print("Error: Directory name " + directory_name + " is not valid.")
            print("Name must not have more than one underscores or spaces or apostrophes in one place.")
            print("Name must not have any other special characters other than space, underscore and apostrophe")
            print("File not processed completely. Exiting")
            sys.exit()

        if current_full_path == '':
            current_full_path = directory_name
        else:
            current_full_path = current_full_path + '/' + get_curr_dir_name(current_full_path) + '_' + directory_name
        print("Creating " + current_full_path)
        directory_name = ''
        os.mkdir(current_full_path)

    if "Topics" in data:
        Topics = data["Topics"]
        if Topics is not None:
            for Topic_dict in Topics:
                process_dict(Topic_dict)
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

process_dict(data)
