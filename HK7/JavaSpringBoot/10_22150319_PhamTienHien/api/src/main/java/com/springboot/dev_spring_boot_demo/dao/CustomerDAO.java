package com.springboot.dev_spring_boot_demo.dao;



import com.springboot.dev_spring_boot_demo.entiy.Customer;

import java.util.List;

public interface CustomerDAO {
    Customer getCustomerById(int id);
    List<Customer> getAllCustomers();
    Customer save(Customer customer);
    Customer updateCustomer(Customer customer);
    void delete(int id);
}
