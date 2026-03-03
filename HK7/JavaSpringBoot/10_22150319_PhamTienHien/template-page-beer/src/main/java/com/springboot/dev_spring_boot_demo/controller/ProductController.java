package com.springboot.dev_spring_boot_demo.controller;

import java.util.List;
import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardCopyOption;
import java.util.UUID;

import com.springboot.dev_spring_boot_demo.entity.Product;
import com.springboot.dev_spring_boot_demo.service.ProductService;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import org.springframework.ui.Model;

@Controller
@RequestMapping("/admin/products")
public class ProductController {

    private ProductService productService;
    
    @Value("${upload.path:/uploads/images}")
    private String uploadPath;

    public ProductController(ProductService productService) {
        this.productService = productService;
    }

    @GetMapping("/list-product")
    public String listProduct(Model model) {
        List<Product> products = productService.findAll();
        model.addAttribute("products", products);
        return "admin/product/list-product";
    }

    @GetMapping("/add-product")
    public String addProduct(Model model) {
        Product product = new Product();
        product.setImagePath("/default/images/cross.svg");
        model.addAttribute("product", product);
        return "admin/product/insert-product";
    }

    @GetMapping("/update-product")
    public String updateProduct(@RequestParam("id") int id, Model model) {
        Product product = productService.findById(id);
        model.addAttribute("product", product);
        return "admin/product/update-product";
    }

    @GetMapping("/delete-product")
    public String deleteProduct(@RequestParam("id") int id) {

        productService.deleteById(id);
        return "redirect:list-product";
    }

    @PostMapping("/save-product")
    public String saveProduct(
            @ModelAttribute("product") Product product,
            @RequestParam(value = "productImage", required = false) MultipartFile productImage) {
        
        // Handle image upload
        if (productImage != null && !productImage.isEmpty()) {
            try {
                // Create upload directory if it doesn't exist
                String uploadDir = System.getProperty("user.dir") + uploadPath;
                Path uploadPath = Paths.get(uploadDir);
                if (!Files.exists(uploadPath)) {
                    Files.createDirectories(uploadPath);
                }
                
                // Generate unique filename
                String uniqueFileName = UUID.randomUUID().toString() + "_" + 
                                       productImage.getOriginalFilename();
                
                // Save file to disk
                Path filePath = uploadPath.resolve(uniqueFileName);
                Files.copy(productImage.getInputStream(), filePath, StandardCopyOption.REPLACE_EXISTING);
                
                // Set image path in product entity (relative to application context)
                product.setImagePath(uploadPath + "/" + uniqueFileName);
                
            } catch (IOException e) {
                // In case of error, set default image
                product.setImagePath("/default/images/cross.svg");
                System.err.println("Failed to save uploaded file: " + e.getMessage());
            }
        } else if (product.getImagePath() == null || product.getImagePath().trim().isEmpty()) {
            // If no new image and no previous image path
            product.setImagePath("/default/images/cross.svg");
        }
        
        productService.save(product);
        return "redirect:list-product";
    }

    @GetMapping("/detail-product")
    public String detailProduct(@RequestParam("id") int id, Model model) {
        Product product = productService.findById(id);
        model.addAttribute("product", product);
        return "pages/detail-product";
    }
}
