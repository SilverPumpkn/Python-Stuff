var current_time = new Date();
var runQuery = "false";

// Convert to EST/EDT timezone
var est_time = new Date(current_time.toLocaleString("en-US", {timeZone: "America/New_York"}));

console.log("UTC time:", current_time);
console.log("EST/EDT time:", est_time);
console.log("EST/EDT hour:", est_time.getHours());

if (est_time.getHours() === 6) {
    console.log("Current time is 6 am EST/EDT: " + est_time);
    console.log(est_time);
    runQuery = "true";
} else {
    console.log("Current time is not 6 am EST/EDT: " + est_time);
    console.log(est_time);
    runQuery = "false";
}

console.log('RunQuery : ' + runQuery);