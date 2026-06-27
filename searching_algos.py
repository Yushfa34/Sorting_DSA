class SearchingAlgorithms:
    """Class containing all searching and matching logic"""
    
    def match(self, match_type, cell_value, term):
        """Determine if a cell value matches the search term based on match type"""
        if match_type == "Contains":
            return term.lower() in cell_value.lower()
        elif match_type == "Starts With":
            return cell_value.lower().startswith(term.lower())
        elif match_type == "Ends With":
            return cell_value.lower().endswith(term.lower())
        else:
            return False