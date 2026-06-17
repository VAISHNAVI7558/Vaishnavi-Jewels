const searchInput = document.getElementById("searchInput");

if(searchInput){

    searchInput.addEventListener("keyup", function () {

        let filter = searchInput.value.toLowerCase();

        let products = document.querySelectorAll(".product");

        products.forEach(function(product){

            let productName = product.querySelector("h3").textContent.toLowerCase();

            if(productName.includes(filter)){
                product.style.display = "block";
            } else {
                product.style.display = "none";
            }

        });

    });

}

// Cart Counter

let cartCount = 0;

const cartCounter = document.getElementById("cart-count");

const buttons = document.querySelectorAll(".card button");

buttons.forEach(function(button){

    button.addEventListener("click", function(){

        cartCount++;

        if(cartCounter){
            cartCounter.textContent = cartCount;
        }

        alert("Product Added To Cart 🛒");

    });

});