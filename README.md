Optimization of Shallow Footing Area in Python

Implemented an optimization algorithm in Python to minimize the base area of a shallow footing. The primary objective was to reduce material usage and cost (Mathematically which is footing area) while ensuring that constraints were satisfied.
	Objective Function: \min\funcapply f(L,B)=L\times B\  - Minimize the area of the footing.
	Decision Variables: L: Length, B: Breadth 
	Constraints:\frac{L}{B}<10, L>B, Q_{max}<Q_{all}(safe soil pressure condition), Area >0
The optimization was carried out using the SciPy library, specifically the scipy.optimize module. The algorithm iteratively evaluates different combinations of L and B, searching for the minimum area that satisfies all constraints. 
