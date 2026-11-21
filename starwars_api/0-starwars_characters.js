#!/usr/bin/node

const request = require('request');
const movieId = process.argv[2];
const url = `https://swapi-api.hbtn.io/api/films/${movieId}/`;

request(url, function (error, response, body) {
  if (error) {
    return;
  }

  const characters = JSON.parse(body).characters;

  function printCharacter (index) {
    if (index >= characters.length) {
      return;
    }

    request(characters[index], function (error, response, body) {
      if (error) {
        return;
      }

      console.log(JSON.parse(body).name);
      printCharacter(index + 1);
    });
  }

  printCharacter(0);
});
