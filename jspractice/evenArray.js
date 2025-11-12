function eve(arr) {
    let arrr2 = []
    for (let i = 0; i <= arr.length; i++) {
        if (arr[i] % 2 == 0) {
            arrr2.push(arr[i])
        }
    }
    return arrr2
}
console.log(eve([1, 2, 3, 4, 5, 6]));
