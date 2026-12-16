---
title: 'mlfeatures and scikit-learn: pipelines, cross-validation, and tuning'
date: 2026-12-09T00:00:00.000Z
people:
  - Emil Hvitfeldt
description: >
  How mlfeatures recipes drop into scikit-learn pipelines so preprocessing is
  fit, cross-validated, and tuned together with the model.
image: featured.png
image-alt: >-
  An illustration of a scikit-learn Pipeline defined in code on the left, with
  pipe.predict(X_test) highlighted. On the right, the pipeline is drawn as a box
  containing a trained RecipeTransformer with five example steps (imputation,
  unknown-level handling, dummy encoding, normalization and PCA) and the values
  each step stored when fitted, followed by a fitted LogisticRegression showing
  its coefficients. A note says the stored values are reused on X_test and
  nothing is re-estimated.
topics:
  - Machine Learning
  - Data Wrangling
software:
  - mlfeatures
other_software:
  - scikit-learn
languages:
  - Python
format: hugo-md
jupyter: python3
filters:
  - strip-html-blank-lines
---


<script src="https://cdn.jsdelivr.net/npm/requirejs@2.3.6/require.min.js" integrity="sha384-c9c+LnTbwQ3aujuU7ULEPVvgLs+Fn6fJUvIGTsuu1ZcCf11fiEubah0ttpca4ntM sha384-6V1/AdqZRWk1KAlWbKBlGhN7VG4iE/yAZcO6NZPMF8od0vukrvr0tg4qY6NSrItx" crossorigin="anonymous"></script>
<script src="https://cdn.jsdelivr.net/npm/jquery@3.5.1/dist/jquery.min.js" integrity="sha384-ZvpUoO/+PpLXR1lu4jmpXWu80pZlYUAfxl5NsBMWOEPSjUn/6Z/hRTt8+pR6L4N2" crossorigin="anonymous" data-relocate-top="true"></script>
<script type="application/javascript">define('jquery', [],function() {return window.jQuery;})</script>


In the [previous post](../../blog/mlfeatures-recipes/) we looked at mlfeatures on its own.
How it worked and what it could do by itself.
We expect that most of the time when you are using mlfeatures,
you will be using it alongside other libraries.
One such way is having the recipe be part of a pipeline alongside a model.
In Python, that model very often lives in [scikit-learn](https://scikit-learn.org/).

This post will show how mlfeatures can be used with scikit-learn.
The main takeaway is that you can use `RecipeTransformer`,
which wraps a recipe so it behaves like any other scikit-learn transformer.

## The adapter

We'll use the credit data that ships with mlfeatures, predicting `Status`.

``` python
from sklearn.model_selection import train_test_split

from mlfeatures.data import credit

credit_train, credit_test = train_test_split(
    credit, train_size=0.75, stratify=credit["Status"], random_state=1
)
X_train, y_train = credit_train.drop("Status"), credit_train["Status"]
X_test, y_test = credit_test.drop("Status"), credit_test["Status"]
```

In scikit-learn you keep the features `X` and the target `y` apart.
We don't do that in mlfeatures,
instead using roles to specify what is what.
You don't have to worry about the difference between the two approaches as they are automatically handled.

You use a recipe by wrapping it in `RecipeTransformer()`,
which turns it into a transformer that a `Pipeline()` accepts.

``` python
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from mlfeatures import (
    Recipe,
    RecipeTransformer,
    StepDummy,
    StepImputeMedian,
    StepImputeMode,
    StepNormalize,
)
from mlfeatures import Selectors as s

recipe = (
    Recipe(data=credit_train, target="Status")
    .add(StepImputeMedian(s.numeric_features()))
    .add(StepImputeMode(s.nominal_features()))
    .add(StepDummy(s.nominal_features()))
    .add(StepNormalize(s.numeric_features()))
)

pipe = Pipeline(
    [
        ("prep", RecipeTransformer(recipe)),
        ("model", LogisticRegression(max_iter=1000)),
    ]
)
pipe.fit(X_train, y_train)
pipe.score(X_test, y_test)
```

    0.7935368043087971

You may have noticed that the recipe was built with `data=credit_train`.
This is technically optional,
it doesn't pull in any data beyond the prototype of the data which is used as input checking.
Nothing is estimated from it until the pipeline is fitted,
and that happens on each fold's training portion alone.

Now that the recipe is inside the pipeline, cross-validation just works.

``` python
from sklearn.model_selection import cross_val_score

cross_val_score(pipe, X_train, y_train, cv=3)
```

    array([0.79982047, 0.79964061, 0.78796047])

## Tuning step arguments

Because a recipe is just part of the pipeline,
its arguments are tunable like any other hyperparameter.
Steps are addressed by their `id`, never by position,
using scikit-learn's usual double-underscore convention:
`<pipeline step>__recipe__<step id>__<argument>`.
Each step has a default id (`StepPca` is `"pca"`, and `StepDropCorr` is `"corr"`),
which you can override with `id=`.

To have something worth tuning we need a step with an argument to vary.
Here is the recipe from above with a `StepPca()` added at the end, for a total of 5 steps.
It has a `num_comp` argument:

``` python
from mlfeatures import StepPca

pca_recipe = (
    Recipe(data=credit_train, target="Status")
    .add(StepImputeMedian(s.numeric_features()))
    .add(StepImputeMode(s.nominal_features()))
    .add(StepDummy(s.nominal_features()))
    .add(StepNormalize(s.numeric_features()))
    .add(StepPca(s.numeric_features(), num_comp=5))
)

pca_pipe = Pipeline(
    [
        ("prep", RecipeTransformer(pca_recipe)),
        ("model", LogisticRegression(max_iter=1000)),
    ]
)
```

You can list the keys that are available:

``` python
[k for k in pca_pipe.get_params() if k.startswith("prep__recipe__pca")]
```

    ['prep__recipe__pca__num_comp',
     'prep__recipe__pca__prefix',
     'prep__recipe__pca__keep_original_cols',
     'prep__recipe__pca__role']

I named the pipeline step `prep` rather than `recipe` on purpose.
Otherwise the keys would read `recipe__recipe__pca__num_comp`,
which is correct but hard to look at.

Let's tune the number of principal components and the model's regularization together.
Because each key carries the step's id,
one grid can vary arguments of the recipe and the model at once.
We use `GridSearchCV` here because it is familiar and easy to read,
not because grid search is the optimal strategy.
The point here is only to show that the recipe's arguments behave like any other pipeline parameter.
They do, so the same keys work anywhere scikit-learn accepts pipeline parameters,
such as `RandomizedSearchCV`.

Here is the grid:

``` python
from sklearn.model_selection import GridSearchCV

grid = {
    "prep__recipe__pca__num_comp": [2, 5, 10],
    "model__C": [0.1, 1.0],
}
search = GridSearchCV(pca_pipe, grid, cv=3)
search.fit(X_train, y_train)
search.best_params_
```

    {'model__C': 0.1, 'prep__recipe__pca__num_comp': 10}

A step's `id` and `columns` are not tunable,
but its other arguments are,
including things like `StepOther(threshold=...)` or `StepDropCorr(threshold=...)`.

None of this changes if the recipe contains a step that uses the target during training,
such as `StepPls()` and `StepClassDistance()`.
You build the pipeline,
cross-validate it,
and tune it with exactly the same code as above,
and `y` is passed to the recipe at fit time for you.

## Feature names and `set_output`

`RecipeTransformer` implements `get_feature_names_out()`,
so it composes inside a `ColumnTransformer` and supports scikit-learn's `set_output` API,
which lets you choose the container `transform()` returns (`"pandas"` or `"polars"`):

``` python
rt = RecipeTransformer(pca_recipe).set_output(transform="pandas")
rt.fit(X_train, y_train).transform(X_test).iloc[:5, :4]
```

<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>

|     | PC1       | PC2      | PC3       | PC4       |
|-----|-----------|----------|-----------|-----------|
| 0   | 1.497695  | 1.724248 | -3.080775 | -0.398042 |
| 1   | 1.036959  | 1.308397 | -0.209640 | 0.483880  |
| 2   | -3.573547 | 0.763836 | 0.321787  | 0.011062  |
| 3   | 1.827422  | 1.426440 | 3.416740  | 2.881111  |
| 4   | -4.422937 | 0.076540 | 0.715642  | -0.782312 |

</div>

Without `set_output`, you get back whichever data frame type you put in.
We'll come back to that in the next blog post.

## What about the target?

The adapter's rule about the target is worth knowing,
because `transform(X)` in scikit-learn never receives `y`.

During fitting, `y` is joined onto `X` under the recipe's target column name.
When transforming, the target column is removed from the output, so you only get the features back.

A recipe step that uses the target *only while fitting* is fine,
because it needs the target at fit time and nothing at transform time.
`StepPls` (partial least squares) and `StepClassDistance` are the two examples:
they learn from the target,
but the columns they produce are computed from the features alone.
You don't need to do anything extra to use them.
Drop one into the recipe and `pipe.fit(X_train, y_train)`, `cross_val_score()`, and `GridSearchCV` all work as shown above.
During cross-validation each fold's `y` is used only for that fold's training portion,
they aren't even passed during `transform()`,
so nothing leaks into the held-out data.

A step that takes the target column as one of its inputs, such as `StepNormalize(["target"])`, can't work,
because the target would be missing at transform time.
`RecipeTransformer` raises a `ValueError` when you fit it rather than failing later on new data.
If you need to transform the target, do it outside the pipeline,
for example with scikit-learn's `TransformedTargetRegressor`.

## What's next

The last post in this series covers the other half of the stack: polars.
We'll look at how mlfeatures works with polars and pandas data frames,
and at the `df.mlf` accessor for trying out steps interactively.
