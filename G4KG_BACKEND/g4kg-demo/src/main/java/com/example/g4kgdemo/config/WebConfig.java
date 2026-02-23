package com.example.g4kgdemo.config;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Configuration;
import org.springframework.web.servlet.config.annotation.CorsRegistry;
import org.springframework.web.servlet.config.annotation.WebMvcConfigurer;

@Configuration
public class WebConfig implements WebMvcConfigurer {

    @Value("${cors.allowed-origins:http://localhost:8080}")
    private String allowedOrigins;

    @Override
    public void addCorsMappings(CorsRegistry registry) {
        registry.addMapping("/**") // 允许所有路径
                .allowedOrigins(allowedOrigins) // 从配置文件读取允许的源
                .allowedMethods("GET", "POST") // 允许的方法
                .allowedHeaders("*") // 允许所有头部
                .allowCredentials(true); // 允许发送 cookies
    }
}
