package com.springboot.dev_spring_boot_demo.rest;


import com.springboot.dev_spring_boot_demo.entiy.Product;
import com.springboot.dev_spring_boot_demo.service.ProductService;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api")
public class ProductRestController {
    private ProductService productService;

    public ProductRestController(ProductService productService) {
        this.productService = productService;
    }

    @GetMapping("/products")
    public List<Product> getProducts() {
        return productService.getAllProducts();
    }

    @GetMapping("/products/{code}")
    public Product getProduct(@PathVariable int code) {
        return productService.getProductByCode(code);
    }

    @PostMapping("/products")
    public Product addProduct(@RequestBody Product product) {
        // Set code to 0 to force creation of new product
        product.setCode(0);
        return productService.addProduct(product);
    }

    @PutMapping("/products/{code}")
    public Product updateProduct(@PathVariable int code, @RequestBody Product product) {
        // Ensure the code in the path matches the code in the product object
        product.setCode(code);
        return productService.updateProduct(product);
    }

    @DeleteMapping("/products/{code}")
    public String deleteProduct(@PathVariable int code) {
        productService.deleteProduct(code);
        return "Delete success product has code= " + code;
    }
}
