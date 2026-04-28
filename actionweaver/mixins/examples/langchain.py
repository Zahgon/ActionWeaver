from actionweaver import action


class LangChainTools:
    def verify_lib_installed(self):
        pass

    @action(name="GoogleSearch")
    def search(self, query: str):
        """
        Perform a Google search and return query results with titles and links.

        :param query: The search query to be used for the Google search.
        """
        pass
