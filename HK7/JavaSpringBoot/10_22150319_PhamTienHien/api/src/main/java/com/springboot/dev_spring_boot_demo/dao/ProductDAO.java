package com.springboot.dev_spring_boot_demo.dao;


import com.springboot.dev_spring_boot_demo.entiy.Product;

import java.util.List;

public interface ProductDAO {
    Product getProductByCode(int code);
    List<Product> getAllProducts();
    Product save(Product product);
    Product updateProduct(Product product);
    void delete(int code);
}
