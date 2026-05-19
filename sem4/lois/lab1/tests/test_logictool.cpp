#include <gtest/gtest.h>
#include <vector>
#include <string>
#include "../src/logictool.h"
#include "../src/node.h"





TEST(LogicToolTest, TestParseVariablesAndSpaces) {
    std::vector<std::string> vars;
    
    Node* root = buildTree("( A1 /\\ ( ! A1 ) )", vars);
    
    ASSERT_EQ(vars.size(), 1);
    EXPECT_EQ(vars[0], "A1"); 
    
    EXPECT_FALSE(evaluate(root, {true}));
    EXPECT_FALSE(evaluate(root, {false}));
    
    deleteTree(root);
}

TEST(LogicToolTest, TestOperators) {
    std::vector<std::string> vars;

    
    Node* rootAnd = buildTree("(A/\\B)", vars);
    EXPECT_TRUE(evaluate(rootAnd, {true, true}));
    EXPECT_FALSE(evaluate(rootAnd, {true, false}));
    deleteTree(rootAnd);

    
    vars.clear();
    Node* rootOr = buildTree("(A\\/B)", vars);
    EXPECT_TRUE(evaluate(rootOr, {false, true}));
    EXPECT_FALSE(evaluate(rootOr, {false, false}));
    deleteTree(rootOr);

    
    vars.clear();
    Node* rootImpl = buildTree("(A->B)", vars);
    EXPECT_FALSE(evaluate(rootImpl, {true, false})); 
    EXPECT_TRUE(evaluate(rootImpl, {false, true}));  
    deleteTree(rootImpl);

    
    vars.clear();
    Node* rootEq = buildTree("(A~B)", vars);
    EXPECT_TRUE(evaluate(rootEq, {true, true}));
    EXPECT_TRUE(evaluate(rootEq, {false, false}));
    EXPECT_FALSE(evaluate(rootEq, {true, false}));
    deleteTree(rootEq);
}

TEST(LogicToolTest, TestConstantsParserBehavior) {
    std::vector<std::string> vars;
    
    
    Node* root = buildTree("(0\\/1)", vars);
    ASSERT_EQ(vars.size(), 2);
    deleteTree(root);
}





TEST(LogicToolTest, TestEvaluateEdgeCases) {
    std::vector<bool> env;
    
    
    EXPECT_FALSE(evaluate(nullptr, env));
    
    
    Node* const0 = new Node(NodeType::CONST_0);
    Node* const1 = new Node(NodeType::CONST_1);
    
    EXPECT_FALSE(evaluate(const0, env));
    EXPECT_TRUE(evaluate(const1, env));
    
    deleteTree(const0);
    deleteTree(const1);
}





TEST(LogicToolTest, ExceptionsAreThrownCorrectly) {
    std::vector<std::string> vars;

    
    EXPECT_THROW(buildTree("", vars), std::string);
    EXPECT_THROW(buildTree("   ", vars), std::string);

    
    EXPECT_THROW(buildTree("!", vars), std::string);
    EXPECT_THROW(buildTree("(A/\\", vars), std::string);

    
    EXPECT_THROW(buildTree("(A/\\B", vars), std::string);

    
    EXPECT_THROW(buildTree("(A*B)", vars), std::string);
    EXPECT_THROW(buildTree("(A B)", vars), std::string);

    
    EXPECT_THROW(buildTree("(A/\\B)C", vars), std::string);
    
    
    EXPECT_THROW(buildTree("A/\\B", vars), std::string);

    
    EXPECT_THROW(buildTree("@", vars), std::string);
}