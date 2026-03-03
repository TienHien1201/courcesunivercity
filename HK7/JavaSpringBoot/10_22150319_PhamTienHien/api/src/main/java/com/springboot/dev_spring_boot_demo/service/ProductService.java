package com.springboot.dev_spring_boot_demo.service;


import com.springboot.dev_spring_boot_demo.entiy.Product;

import java.util.List;

public interface ProductService {
    Product getProductByCode(int code);
    List<Product> getAllProducts();
    Product addProduct(Product product);
    Product updateProduct(Product product);
    void deleteProduct(int code);
}
