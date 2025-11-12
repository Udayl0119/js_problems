// 1

// function maxi(arr){
//     let max = ''

//     for(let i=0;i<=arr.length;i++){
//         if(arr[i]>max)
//             max=arr[i]
//     }
//     return max
// }
// console.log(maxi([2,3,23,64,1,45]));


// 2

const name = (arr) => {

    return Math.max(...arr)
    
}
console.log(name([2,3,23,64,1,45,4444]));

