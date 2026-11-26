import re

def is_allowed(string):
    characherRegex = re.compile(r'[^a-zA-Z0-9.]')
    string = characherRegex.search(string)
    return not bool(string)

# Press the green button in the gutter to run the script.
if __name__ == '__main__':


    p = re.compile('ab')
    print(p.findall("ababbaabbb"))

    p = re.compile('ab*')
    print(p.findall("ababbaabbb"))

    pattern = r"12"
    string = "123zz123bknsenk123"
    match = re.match(pattern, string)
    print(match.group())
    

    #russian phone number
    pattern = r"\+7-[0123456789]{3}-[0-9]{3}-[0-9]{2}-[0-9]{2}"
    n1 = "Number: +7-951-912-33-44"
    m1 = re.match(pattern, n1)
    if m1 is not None:
        m1 = re.match(pattern, n1)
        print(m1.group())

    n2 = "+33-951-912-33-44"
    m2 = re.match(pattern, n2)
    if m2 is not None:
        print(m2.group())

    n3 = "+7-951-912-33"
    m3 = re.match(pattern, n3)
    if m3 is not None:
        print(m3.group())

    n4 = "+7-000-000-00-00"
    m4 = re.match(pattern, n4)
    if m4 is not None:
        m4 = re.match(pattern, n4)
        print(m4.group())
        


    # raw string
    print('\\d')
    print(r'\d')

    #
    pattern = r"(.,.,.)"
    string = "(1as,2,3) (3,5,4) llfld (1,5,3)"
    m = re.search(pattern, string)
    print(m.group())
    print(m.span())

    print(is_allowed("abghfGDHS099"))
    print(is_allowed("fGDHS099"))
    print(is_allowed("abghfGDHS099++"))
    

    print(re.sub(r"c=([0-9]{1,3}),([0-9]{1,3}),([0-9]{1,3})", r"c=\g<3>,\g<2>,\g<1>", "c=13,0,255 c=0,45,21"))

    print(re.sub(r"c=([0-9]?),([0-9]?),([0-9]?)", r"с=0,0,0", "c=13,0,255 c=0,45,21 c=3,4,5"))
    
    #replacing
    #bgr coding
    s = "( 0, 0, 255) ( 128, 0, 0) ( 255, 128, 64)"
    m = re.findall(r"[0-9]{1,3}", s)
    print(m)
    #simple binarization task
    s = re.sub(r"[1-9]{1,3}",'255', s)
    
    print(s)
    

    s = 'Iva?n 94    Svetlana    2302?    Dict '
    # replacing
    s = re.sub(r' +', ' ', s)
    s = re.sub(r' +$', '', s)
    print(s)

    #string splitting
    res = re.split(r'[ .,?!:]+', s)
    print(res)
    

    #iterating
    pattern = r'-1([0-1]{0,1})+1'
    text = '1-1001010-1-1-1-101-1010110010010-110-10000001-101'

    for match in re.finditer(pattern, text):
        # Start index of match (integer)
        sStart = match.start()
        # Final index of match (integer)
        sEnd = match.end()

        # Complete match (string)
        sGroup = match.group()
        # Print match
        print('Match "{}" found at: [{},{}]'.format(sGroup, sStart, sEnd))


