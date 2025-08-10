from flask import Response, request
from lxml import etree
from lxml.etree import Element, SubElement

    #setup the namespaces
namespace ={
    'soapenv':'http://schemas.xmlsoap.org/soap/envelope',
    'ns':"http://172.0.0.1/registration"
} 

#Function to receive the xml payload
def receive_xml():
    #receive the payload
    raw_xml = request.data.decode("utf-8")

    if raw_xml:
        root = etree.fromstring(raw_xml)

    else:
        message = "No data Received"
        response = create_xml(message, 400)
        return response

    #Parse the xml

    

    #receive the values
    registration_details=root.xpath('//ns:RegistrationRequest', namespaces=namespace)
    print(registration_details)

    person_details={}
    for detail in registration_details:
        first_name= detail.find('ns:fname', namespaces=namespace).text
        print(first_name)
        last_name=detail.find('ns:lname', namespaces=namespace).text
        print(last_name)
        email=detail.find('ns:email', namespaces=namespace).text
        print(email)
        occupation = detail.find('ns:occupation', namespaces=namespace).text
        print(occupation)

    #pass them to second function
    is_allowed = check_occupation(occupation)
    if is_allowed == 'allowed':
        return_response = create_xml("Registration Success")
        if return_response:
            status_code=201
            return Response(return_response, status=status_code, mimetype='text/xml')
        
        else:
            print("No response received from create_xml")

    elif is_allowed != 'allowed':
        return_response = create_xml("Registration Not Allowed")
        if return_response ==None:
            print("No response received from create xml")
        
        else:
            status_code = 401
            return Response(return_response, status=status_code, mimetype='text/xml')
        
        
#Function to check whether the occupation is within the given occupations
def check_occupation(occupation):
    allowed =['Engineer', 'Doctor', 'Farmer']
    if occupation in allowed:
        return 'allowed'
    else:
        return 'not_allowed'


#Function to create xml
def create_xml(value):
    #create envelope
    envelope =Element(f"{{{namespace['soapenv']}}}Envelope", nsmap=namespace)

    #create the body to hold the response
    body =SubElement(envelope, f"{{{namespace['soapenv']}}}Body")


    #create the response body
    responsebody = SubElement(body, f"{{{namespace['ns']}}}RegistrationResponse")
    response_message = SubElement(responsebody, f"{{{namespace['ns']}}}message")
    response_message.text = value

    response_xml = etree.tostring(envelope, pretty_print=True, encoding='utf-8')
    print(response_xml)
    status_code=201
    return response_xml

#create and return the response