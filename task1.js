
//---1.print array elements
let students = ["arun","meera","rahul","anu", "john" ];

students.forEach(student => {
    console.log(student);
});  
//--2.print number with index
numbers=[10,20,30,40,50]

numbers.forEach(number=>{
    console.log(number)
} )

//---3.total marks with index
const marks=[ 40, 50,80,35,90]

let total=0;

marks.forEach(mark=>{
    total +=mark;
});

console.log(total)

//--4.print even numbers
const numbers1=[1,2,3,4,5,6,7,8,9,10]
numbers1.forEach(number=>{
    if(number % 2==0){
        console.log(number)
    }
}) 

//--5.display products
let products=["bat","ball","tennis","rugby"];
products.forEach(product=>{
    console.log(products)  
}); 

//---USING MAP METHOD--//

//--6.double the numbers
let numbers2=[2,4,6,8,10];
let double=[]
double=numbers2.map(number=>{
    return number*2;
})
console.log(double) 

//--7.square the numbers--//
let numbers3=[1,2,3,4,5];
let square=[]
square=numbers3.map(number=>{
    return number*number;
})
console.log(square)

//--8.convert to uppercase//
let names=["aydhin","kasim","bilal","rithul"];
let names1=[]
names1=names.map(name=>{
    return name.toUpperCase();
})
console.log(names1)

//--9.Add tax to prices--//
let prices=[100,200,300,400,];
let taxes=[]
prices.map(price=>{
    let tax= price/10;
    let total= price+tax;
    taxes.push(total); 
})
 console.log(taxes)

 //--10.convert temperature--//
 let temperatures=[18,21,24,26,28];
 let fahrenheit= temperatures.map((c)=>(c*9/5)+32);
 console.log(fahrenheit)

 //--ARRAY QN USING FILTER METHOD--//

 //--11.filter even numbers--//
 let numbers5=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20];
    let evenNumbers= numbers5.filter(number=>{
        return number%2==0;
    })
    console.log(evenNumbers)

//--12.Numbers greater than 50--//
let numbrs=[10,65,30,80,45,90,20];
let d=numbrs.filter(number=>{
    return number>50;
}) 
console.log(d)

//--13.filter passing students--//
let marks1=[35,80,45,90,25,70];
let pass=marks1.filter(mark=>{
    return mark>=40;
})
console.log(pass)

//--14.///
let bros=["aju","anas","rithul","Ashique", "Rinshad" ];
let bro=bros.filter(bro=>{
    return bro.length>4;
})
console.log(bro)




   