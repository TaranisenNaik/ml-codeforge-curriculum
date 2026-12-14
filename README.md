# ML CodeForge Curriculum (132 Problems — 12 Modules)

Complete from-scratch Machine Learning & Deep Learning curriculum for the **ML CodeForge** VS Code extension.

## Repository Structure
```text
.
├── index.json              # Master list of all 132 problems (IDs, sequence, prerequisites, paths)
├── problems/               # Individual problem JSON specs (M001.json ... D012.json)
└── tests/                  # Individual Python unittest files (test_M001.py ... test_D012.py)
```

## Push to Your GitHub Repository
```bash
git add .
git commit -m "Add full 12-module ML & DL curriculum (132 problems)"
git push -u origin main
```

## Modules Overview

### Module 1: NumPy and mathematical utilities (16 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| M001 | Calculate Mean | `math_utils.py` | `calculate_mean` | None |
| M002 | Calculate Weighted Mean | `math_utils.py` | `calculate_weighted_mean` | M001 |
| M003 | Calculate Median | `math_utils.py` | `calculate_median` | None |
| M004 | Calculate Variance | `math_utils.py` | `calculate_variance` | M001 |
| M005 | Calculate Standard Deviation | `math_utils.py` | `calculate_std` | M004 |
| M006 | Calculate Covariance | `statistics.py` | `calculate_covariance` | M001 |
| M007 | Calculate Correlation | `statistics.py` | `calculate_correlation` | M005, M006 |
| M008 | Calculate Percentiles | `statistics.py` | `calculate_percentile` | M003 |
| M009 | Implement Matrix Transpose | `matrix_ops.py` | `matrix_transpose` | None |
| M010 | Implement Matrix Multiplication | `matrix_ops.py` | `matrix_multiply` | M009, M013 |
| M011 | Calculate Matrix Determinant | `matrix_ops.py` | `matrix_determinant` | M009 |
| M012 | Calculate Matrix Inverse | `matrix_ops.py` | `matrix_inverse` | M011 |
| M013 | Calculate Vector Dot Product | `matrix_ops.py` | `dot_product` | None |
| M014 | Calculate Euclidean Distance | `distance.py` | `euclidean_distance` | None |
| M015 | Calculate Manhattan Distance | `distance.py` | `manhattan_distance` | None |
| M016 | Calculate Cosine Similarity | `distance.py` | `cosine_similarity` | M013 |

### Module 2: Data preprocessing (12 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| P001 | Handle Missing Values | `imputation.py` | `SimpleImputer` | M001, M003 |
| P002 | Implement Min-Max Scaling | `scalers.py` | `MinMaxScaler` | None |
| P003 | Implement Standardization | `scalers.py` | `StandardScaler` | M001, M005 |
| P004 | Implement Robust Scaling | `scalers.py` | `RobustScaler` | M003, M008 |
| P005 | Implement One-Hot Encoding | `encoders.py` | `OneHotEncoder` | None |
| P006 | Implement Label Encoding | `encoders.py` | `LabelEncoder` | None |
| P007 | Implement Train-Test Split | `data_split.py` | `train_test_split` | P009 |
| P008 | Implement K-Fold Splitting | `data_split.py` | `k_fold_split` | P009 |
| P009 | Implement Shuffle Dataset | `data_split.py` | `shuffle_dataset` | None |
| P010 | Implement Polynomial Features | `feature_engineering.py` | `polynomial_features` | None |
| P011 | Implement Feature Selection by Variance | `feature_selection.py` | `VarianceThreshold` | M004 |
| P012 | Implement a Data Pipeline | `pipeline.py` | `Pipeline` | P002, P003 |

### Module 3: Probability and statistics (9 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| S001 | Implement Bernoulli Distribution | `distributions.py` | `bernoulli_pmf` | None |
| S002 | Implement Binomial Distribution | `distributions.py` | `binomial_pmf` | S001 |
| S003 | Implement Normal Distribution | `distributions.py` | `normal_cdf` | None |
| S004 | Calculate Probability Density | `distributions.py` | `normal_pdf` | S003 |
| S005 | Implement Bayes' Theorem | `probability.py` | `bayes_theorem` | None |
| S006 | Calculate Z-Score | `statistics.py` | `calculate_z_scores` | M001, M005 |
| S007 | Calculate Entropy | `information_theory.py` | `calculate_entropy` | None |
| S008 | Calculate Information Gain | `information_theory.py` | `information_gain` | S007 |
| S009 | Calculate Gini Impurity | `information_theory.py` | `gini_impurity` | None |

### Module 4: Loss functions (7 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| L001 | Mean Squared Error | `regression_losses.py` | `mse_loss` | M001 |
| L002 | Mean Absolute Error | `regression_losses.py` | `mae_loss` | M001 |
| L003 | Root Mean Squared Error | `regression_losses.py` | `rmse_loss` | L001 |
| L004 | Binary Cross Entropy | `classification_losses.py` | `binary_cross_entropy` | M001 |
| L005 | Categorical Cross Entropy | `classification_losses.py` | `categorical_cross_entropy` | L004 |
| L006 | Hinge Loss | `classification_losses.py` | `hinge_loss` | M001 |
| L007 | Huber Loss | `regression_losses.py` | `huber_loss` | L001, L002 |

### Module 5: Activation functions (7 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| A001 | Implement Sigmoid | `activations.py` | `sigmoid` | None |
| A002 | Implement ReLU | `activations.py` | `relu` | None |
| A003 | Implement Leaky ReLU | `activations.py` | `leaky_relu` | A002 |
| A004 | Implement Tanh | `activations.py` | `tanh` | None |
| A005 | Implement Softmax | `activations.py` | `softmax` | A001 |
| A006 | Implement GELU | `activations.py` | `gelu` | S003, A004 |
| A007 | Implement ELU | `activations.py` | `elu` | A002 |

### Module 6: Gradients and optimization (13 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| G001 | Calculate Numerical Derivative | `numerical_gradients.py` | `numerical_derivative` | None |
| G002 | Calculate MSE Gradient | `regression_gradients.py` | `mse_gradient` | L001 |
| G003 | Calculate MAE Gradient | `regression_gradients.py` | `mae_gradient` | L002 |
| G004 | Calculate Sigmoid Derivative | `activation_gradients.py` | `sigmoid_derivative` | A001 |
| G005 | Calculate ReLU Derivative | `activation_gradients.py` | `relu_derivative` | A002 |
| G006 | Implement Gradient Descent Update | `optimizers.py` | `gradient_descent_step` | G001 |
| G007 | Implement Stochastic Gradient Descent | `optimizers.py` | `SGD` | G006 |
| G008 | Implement Mini-Batch Gradient Descent | `optimizers.py` | `create_mini_batches` | P009, G007 |
| G009 | Implement Momentum | `optimizers.py` | `Momentum` | G007 |
| G010 | Implement RMSProp | `optimizers.py` | `RMSProp` | G007 |
| G011 | Implement Adam | `optimizers.py` | `Adam` | G009, G010 |
| G012 | Implement Learning Rate Decay | `schedulers.py` | `exponential_decay` | G006 |
| G013 | Implement Gradient Clipping | `optimizers.py` | `clip_gradients` | M013 |

### Module 7: Regression algorithms (8 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| R001 | Implement Linear Prediction | `linear_model.py` | `linear_predict` | M010 |
| R002 | Calculate Linear Regression Cost | `linear_model.py` | `linear_regression_cost` | R001, L001 |
| R003 | Train Linear Regression Using Gradient Descent | `linear_model.py` | `LinearRegressionGD` | R002, G002, G006 |
| R004 | Implement Multiple Linear Regression | `linear_model.py` | `MultipleLinearRegression` | R003, M012 |
| R005 | Implement Polynomial Regression | `polynomial_regression.py` | `PolynomialRegression` | P010, R004 |
| R006 | Implement Ridge Regression | `regularization.py` | `RidgeRegression` | R003 |
| R007 | Implement Lasso Regression | `regularization.py` | `LassoRegression` | R003 |
| R008 | Implement Elastic Net | `regularization.py` | `ElasticNet` | R006, R007 |

### Module 8: Classification algorithms (13 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| C001 | Implement Logistic Prediction | `logistic_regression.py` | `logistic_predict_proba` | A001, R001 |
| C002 | Calculate Logistic Regression Loss | `logistic_regression.py` | `logistic_loss` | C001, L004 |
| C003 | Calculate Logistic Regression Gradient | `logistic_regression.py` | `logistic_gradient` | C002 |
| C004 | Train Logistic Regression | `logistic_regression.py` | `LogisticRegression` | C003, G006 |
| C005 | Implement K-Nearest Neighbours | `knn.py` | `KNNClassifier` | M014 |
| C006 | Implement Naive Bayes | `naive_bayes.py` | `GaussianNB` | S004, S005 |
| C007 | Implement Decision Tree Splitting | `decision_tree.py` | `find_best_split` | S008, S009 |
| C008 | Implement Decision Tree Classification | `decision_tree.py` | `DecisionTreeClassifier` | C007 |
| C009 | Implement Random Forest | `random_forest.py` | `RandomForestClassifier` | C008 |
| C010 | Implement Support Vector Machine | `svm.py` | `LinearSVM` | L006, G006 |
| C011 | Implement K-Means Clustering | `kmeans.py` | `KMeans` | M014 |
| C012 | Implement DBSCAN | `dbscan.py` | `DBSCAN` | M014 |
| C013 | Implement Hierarchical Clustering | `hierarchical_clustering.py` | `AgglomerativeClustering` | M014 |

### Module 9: Model evaluation (12 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| E001 | Calculate Accuracy | `classification_metrics.py` | `accuracy_score` | None |
| E002 | Calculate Precision | `classification_metrics.py` | `precision_score` | E005 |
| E003 | Calculate Recall | `classification_metrics.py` | `recall_score` | E005 |
| E004 | Calculate F1 Score | `classification_metrics.py` | `f1_score` | E002, E003 |
| E005 | Implement Confusion Matrix | `classification_metrics.py` | `confusion_matrix` | None |
| E006 | Calculate ROC Curve | `roc_auc.py` | `roc_curve` | E005 |
| E007 | Calculate AUC | `roc_auc.py` | `roc_auc_score` | E006 |
| E008 | Calculate R-Squared | `regression_metrics.py` | `r2_score` | M001 |
| E009 | Calculate Adjusted R-Squared | `regression_metrics.py` | `adjusted_r2_score` | E008 |
| E010 | Calculate Mean Absolute Percentage Error | `regression_metrics.py` | `mape_score` | M001 |
| E011 | Implement Cross-Validation | `model_selection.py` | `cross_val_score` | P008, E001 |
| E012 | Implement Grid Search | `model_selection.py` | `grid_search` | E011 |

### Module 10: Neural network components (14 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| N001 | Implement a Neuron | `neuron.py` | `Neuron` | M013, A001 |
| N002 | Implement Dense Layer Forward Pass | `layers.py` | `dense_forward` | M010 |
| N003 | Implement Dense Layer Backward Pass | `layers.py` | `dense_backward` | N002 |
| N004 | Implement Weight Initialization | `initialization.py` | `random_normal_init` | None |
| N005 | Implement Xavier Initialization | `initialization.py` | `xavier_init` | N004 |
| N006 | Implement He Initialization | `initialization.py` | `he_init` | N004 |
| N007 | Implement Dropout Forward Pass | `regularization.py` | `dropout_forward` | None |
| N008 | Implement Dropout Backward Pass | `regularization.py` | `dropout_backward` | N007 |
| N009 | Implement Batch Normalization | `normalization.py` | `batch_norm_forward` | M001, M004 |
| N010 | Implement Layer Normalization | `normalization.py` | `layer_norm_forward` | N009 |
| N011 | Implement Sequential Model | `models.py` | `Sequential` | N002, N003 |
| N012 | Implement Neural Network Training Loop | `trainer.py` | `train_model` | N011, G006 |
| N013 | Implement Backpropagation for a Two-Layer Network | `backpropagation.py` | `two_layer_backprop` | N003, G005, G002 |
| N014 | Implement a Multi-Layer Perceptron | `mlp.py` | `MLP` | N006, N013 |

### Module 11: Convolutional Neural Networks (9 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| CNN001 | Implement 2D Convolution | `convolution.py` | `conv2d` | M010 |
| CNN002 | Implement Padding | `convolution.py` | `pad2d` | None |
| CNN003 | Implement Stride | `convolution.py` | `conv2d_strided` | CNN001, CNN002 |
| CNN004 | Implement Max Pooling | `pooling.py` | `max_pool2d` | None |
| CNN005 | Implement Average Pooling | `pooling.py` | `avg_pool2d` | CNN004 |
| CNN006 | Implement Flatten Layer | `layers.py` | `Flatten` | N002 |
| CNN007 | Implement Convolution Backward Pass | `convolution.py` | `conv2d_backward` | CNN001 |
| CNN008 | Implement Pooling Backward Pass | `pooling.py` | `max_pool2d_backward` | CNN004 |
| CNN009 | Build a Simple CNN | `cnn.py` | `SimpleCNN` | CNN003, CNN004, CNN006, N002, A002 |

### Module 12: Advanced Deep Learning (12 problems)
| ID | Problem | File | Target | Prerequisites |
|---|---|---|---|---|
| D001 | Implement Embedding Layer | `embeddings.py` | `Embedding` | N004 |
| D002 | Implement Positional Encoding | `positional_encoding.py` | `sinusoidal_positional_encoding` | D001 |
| D003 | Implement Scaled Dot-Product Attention | `attention.py` | `scaled_dot_product_attention` | M010, A005 |
| D004 | Implement Multi-Head Attention | `attention.py` | `MultiHeadAttention` | D003 |
| D005 | Implement Transformer Feed-Forward Network | `transformer.py` | `FeedForwardNetwork` | N002, A002 |
| D006 | Implement Residual Connections | `transformer.py` | `residual_add` | None |
| D007 | Implement Layer Normalization for Transformers | `normalization.py` | `TransformerLayerNorm` | N010 |
| D008 | Build a Transformer Encoder Block | `transformer.py` | `TransformerEncoderBlock` | D004, D005, D006, D007 |
| D009 | Implement Simple RNN Forward Pass | `rnn.py` | `SimpleRNN` | M010, A004 |
| D010 | Implement LSTM Cell | `lstm.py` | `LSTMCell` | D009, A001 |
| D011 | Implement GRU Cell | `gru.py` | `GRUCell` | D009, A001 |
| D012 | Implement Beam Search | `decoding.py` | `beam_search` | A005 |
