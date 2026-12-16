function getBathValue() {
  var uiBathrooms = document.getElementsByName("uiBathrooms");
  for (var i = 0; i < uiBathrooms.length; i++) {
    if (uiBathrooms[i].checked) {
      return parseInt(uiBathrooms[i].value);
    }
  }
  return -1; // Invalid
}

function getBHKValue() {
  var uiBHK = document.getElementsByName("uiBHK");
  for (var i = 0; i < uiBHK.length; i++) {
    if (uiBHK[i].checked) {
      return parseInt(uiBHK[i].value);
    }
  }
  return -1; // Invalid
}

function onClickedEstimatePrice() {
  console.log("Estimate price button clicked");
  var sqft = parseFloat(document.getElementById("uiSqft").value);
  var bhk = getBHKValue();
  var bathrooms = getBathValue();
  var location = document.getElementById("uiLocations").value;

  if (!sqft || bhk < 0 || bathrooms < 0 || !location) {
    alert("Please enter all fields correctly.");
    return;
  }

  var url = "http://localhost:5000/api/predict_home_price";

  $.ajax({
    url: url,
    type: "POST",
    contentType: "application/json",
    data: JSON.stringify({
      total_sqft: sqft,
      bhk: bhk,
      bath: bathrooms,
      location: location.toLowerCase(),
    }),
    success: function (data) {
      console.log("Success", data);
      document.getElementById("uiEstimatedPrice").innerHTML =
        "<h2>" + data.estimated_price + " Lakh</h2>";
    },
    error: function (xhr, status, error) {
      console.error("Error: ", error);
      alert("Error communicating with server.");
    },
  });
}

function onPageLoad() {
  console.log("Document loaded");
  var url = "http://localhost:5000/api/get_location_names";

  $.get(url, function (data, status) {
    if (data) {
      var locations = data.locations;
      var uiLocations = document.getElementById("uiLocations");
      uiLocations.innerHTML = '<option value="" disabled selected>Choose a Location</option>';
      locations.forEach(function (loc) {
        var opt = document.createElement("option");
        opt.value = loc.toLowerCase();
        opt.innerText = loc;
        uiLocations.appendChild(opt);
      });
    }
  }).fail(function () {
    alert("Failed to load locations from server.");
  });
}

window.onload = onPageLoad;
