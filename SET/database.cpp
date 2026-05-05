#include<iostream>
#include<string.h>
using namespace std;
class student
{ 
    private:
    string name;
    int rollno;
    string studclass;
    char division;
    string dob;
    string bloodgrp;
    string contactadress;
    string telephone;
    string drivelicence;
    static int studentcount;
    public:
    student()  //default
    {
    name="unknown";
    rollno=0;
    studclass="unknown";
    division='x';
     dob="00-00-0000";
     bloodgrp="unknown";
     contactadress="unknown";
     telephone="unknown";
     drivelicence="unknown";
     studentcount++;
   }
   student( string n,int r,string st,char d,string db,string bgrp,string cad,string tele,string drive)
   {
    strcpy(name,n);
    rollno=r;
    strcpy(studclass,st);
    division=d;
     strcpy(dob,db);
    strcpy(bloodgrp,bgrp);
     strcpy(contactadress,cad);
     strcpy(telephone,tele);
     strcpy(drivelicence,drive);
     studentcount++;
   }
 void display()
 {
     cout << "Name: " << name << endl;
        cout << "Roll Number: " << rollno<< endl;
        cout << "Class: " <<studclass << endl;
        cout << "Division: " << division << endl;
        cout << "Date of Birth: " << dob << endl;
        cout << "Blood Group: " << bloodgrp << endl;
        cout << "Contact Address: " << contactadress << endl;
        cout << "Telephone Number: " << telephone << endl;
        cout << "Driving License Number: " << drivelicence << endl;
 }

};
int main()
{
    student s1("ram",30,'S',"SE-A","09-05-2005","A+","ravet","9067813273","re452");
    s1.display()
    return 0;
}