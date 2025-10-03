// 
$(document).ready(function (){
    $("#filter").on('click',function (){
        $.ajax({
            contentType: 'application/json',
            url: '/shop/filter',
            type: 'post',
            data: $("#select").val(),
            success: function (response){

                $("#products").empty()
                // $()
                // $('<div>')
                // $('<div>', {id: 'product'})
                for (let product of response['products']){
                    let productDiv = $('<div>', {id: 'product'})
                    productDiv.append($('<hr>'))
                    productDiv.append($('<img>', {src: `/shop/static/images/products/${product.product_name}.png`, width: "200px", height: '200px'}))
                    productDiv.append($('<h4>', {text: `Назва продукту: ${product.product_name}`}))
                    // Працюємо тут, додаємо всю інформацію по продукту 
                    $("#products").append(productDiv) 
                }
            }
        })
    })   
})