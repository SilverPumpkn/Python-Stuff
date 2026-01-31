pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

const response = pm.response.json();
const nonFictionBooks = response.filter((book) => book.available === true);

console.log(nonFictionBooks[0]);

const book = nonFictionBooks[0];
…   pm.expect(book.available).to.eql(true);
    pm.expect(book.type).to.eql('non-fiction');
    pm.expect(book["current-stock"]).to.be.above("20");


});


pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

const response = pm.response.json();
const nonFictionBooks = response.filter((book) => book.available === true);

console.log(nonFictionBooks[0]);

const book = nonFictionBooks[0];
…    pm.expect(book.type).to.eql('non-fiction');
    pm.expect(book["current-stock"]).to.be.above(20); // Fixed the syntax for accessing current-stock and removed quotes from 20
});
