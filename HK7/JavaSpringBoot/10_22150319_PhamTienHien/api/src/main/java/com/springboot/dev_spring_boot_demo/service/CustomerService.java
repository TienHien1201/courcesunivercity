package com.springboot.dev_spring_boot_demo.service;



import com.springboot.dev_spring_boot_demo.entiy.Customer;

import java.util.List;

public interface CustomerService {
    Customer getCustomerById(int id);
    List<Customer> getAllCustomers();
    Customer addCustomer(Customer customer);
    Customer updateCustomer(Customer customer);
    void deleteCustomer(int id);
}
