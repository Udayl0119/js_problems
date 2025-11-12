function findLargestElement(nestedArray) {

    let largest = nestedArray[0][0];

    for (let arr of nestedArray) {

        for (let num of arr) {

            if (num > largest) {

                largest = num;
            }
        }
    }

    return largest;
}
console.log(findLargestElement([[1,3,2,44],[34,654,654,5432]]));
