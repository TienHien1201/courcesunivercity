package com.springboot.dev_spring_boot_demo.service;


import com.springboot.dev_spring_boot_demo.dao.CustomerDAO;
import com.springboot.dev_spring_boot_demo.entiy.Customer;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class CustomerServiceImp implements CustomerService {
    private CustomerDAO customerDAO;

    public CustomerServiceImp(CustomerDAO customerDAO) {
        this.customerDAO = customerDAO;
    }

    @Override
    public Customer getCustomerById(int id) {
        return customerDAO.getCustomerById(id);
    }

    @Override
    public List<Customer> getAllCustomers() {
        return customerDAO.getAllCustomers();
    }

    @Override
    public Customer addCustomer(Customer customer) {
        return customerDAO.save(customer);
    }

    @Override
    public void deleteCustomer(int id) {
        customerDAO.delete(id);
    }

    @Override
    public Customer updateCustomer(Customer customer) {
        return customerDAO.updateCustomer(customer);
    }
}
