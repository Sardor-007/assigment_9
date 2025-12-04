def parse_tag(tag_string,required_labels):
    if tag_string[0]== "*":
        return "Error: read error."
    else:
     new_string = tag_string[:0]
     first = new_string.split("/")

     our_labels = []
     mising_is = []
     our_values= []
     for i in first:
        label,value = i.split("#")
        if label in required_labels:
            our_labels.append(label)
            our_values.append(value)
        else:
           missing_is.append(label)


