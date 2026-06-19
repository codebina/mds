#include <iostream>
#include <map>
#include <vector>
#include <string>
#include <algorithm>

int main() {
    std::map<std::string, std::vector<int>> gradebook = {
        {"alice",   {90, 85, 92}},
        {"bob",     {78, 88}},
        {"charlie", {95, 70, 80}},
    };

    std::map<std::string, int> averages;
    
    for (auto& pair : gradebook) {
        std::string name = pair.first;
        std::vector<int> scores = pair.second;
        
        int sum = 0;
        for (int s : scores) sum += s;
        averages[name] = sum / scores.size();
    }

    std::vector<std::pair<std::string, int>> sorted_averages(averages.begin(), averages.end());

    std::sort(sorted_averages.begin(), sorted_averages.end(), [](const auto& a, const auto& b) {
        return a.second > b.second;
    });

    std::cout << "Rankings:" << std::endl;
    
    for (const auto& pair : sorted_averages) {
        std::cout << "  " << pair.first << ": " << pair.second << std::endl;
    }

    return 0;
}